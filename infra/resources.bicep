param location string
param environmentName string
param tags object

@description('Monthly budget, in the subscription billing currency')
param budgetAmount int = 1000
param budgetEmail string
param budgetStartDate string = utcNow('yyyy-MM-01')

param principalId string
param chatModelName string = 'gpt-5-mini'
param chatModelVersion string = '2025-08-07'

var suffix = 'trendscout-${environmentName}'

var token = uniqueString(subscription().id, environmentName)

resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: 'kv-${token}'
  location: location
  tags: tags
  properties: {
    tenantId: subscription().tenantId
    sku: {
      // pay per operation; ~free when idle
      family: 'A'
      name: 'standard'
    }
    enableRbacAuthorization: true // Entra roles, not old access policies
    softDeleteRetentionInDays: 7 // minimum
  }
}

resource storage 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: 'st${token}'
  location: location
  tags: tags
  kind: 'StorageV2'
  sku: {
    name: 'Standard_LRS' // cheapest redundancy
  }
  properties: {
    allowBlobPublicAccess: false
    minimumTlsVersion: 'TLS1_2'
    allowSharedKeyAccess: false // no keys; managed identity only
  }
}

resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-${suffix}'
  location: location
  tags: tags
  properties: {
    retentionInDays: 30 // minimum
    sku: {
      name: 'PerGB2018' // pay per GB ingested; ~free when idle
    }
    workspaceCapping: {
      dailyQuotaGb: 1 // cost guardrail: stop ingesting after 1 GB/day
    }
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'appi-${suffix}'
  location: location
  tags: tags
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logs.id
  }
}

resource budget 'Microsoft.Consumption/budgets@2023-11-01' = {
  name: 'budget-${suffix}'
  properties: {
    category: 'Cost'
    amount: budgetAmount
    timeGrain: 'Monthly'
    timePeriod: {
      startDate: budgetStartDate
    }
    notifications: {
      actual80: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: [
          budgetEmail
        ]
      }
      forecast100: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        thresholdType: 'Forecasted'
        contactEmails: [
          budgetEmail
        ]
      }
    }
  }
}

resource foundry 'Microsoft.CognitiveServices/accounts@2025-06-01' = {
  name: 'aif-${token}'
  location: location
  tags: tags
  kind: 'AIServices'
  sku: { name: 'S0' }
  identity: { type: 'SystemAssigned' }
  properties: {
    customSubDomainName: 'aif-${token}' // becomes https://aif-<token>.openai.azure.com
    allowProjectManagement: true // can't be changed later (needed in Stage 3)
    disableLocalAuth: true // no API keys, Entra ID only
    publicNetworkAccess: 'Enabled'
  }
}

resource chatModel 'Microsoft.CognitiveServices/accounts/deployments@2025-06-01' = {
  parent: foundry
  name: chatModelName
  sku: {
    name: 'GlobalStandard' // pay per token; idle = 0
    capacity: 10 // 10k tokens/minute limit
  }
  properties: {
    model: { format: 'OpenAI', name: chatModelName, version: chatModelVersion }
  }
}

// Built-in role "Cognitive Services OpenAI User" (its fixed ID in every tenant)
var openAiUserRoleId = '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd'

resource meCanCallModel 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(foundry.id, principalId, openAiUserRoleId) // stable ID, so re-runs are idempotent
  scope: foundry
  properties: {
    principalId: principalId
    principalType: 'User'
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', openAiUserRoleId)
  }
}
output appInsightsConnectionString string = appInsights.properties.ConnectionString
output keyVaultName string = keyVault.name
output storageAccountName string = storage.name
output openAiEndpoint string = 'https://${foundry.properties.customSubDomainName}.openai.azure.com/openai/v1/'
output chatDeployment string = chatModel.name
