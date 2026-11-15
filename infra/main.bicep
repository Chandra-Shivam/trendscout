targetScope = 'subscription'

@minLength(1)
@maxLength(64)
@description('azd environment name, e.g. dev')
param environmentName string

@description('Azure region for all resources')
param location string

@description('Email to receive budget notifications')
param budgetEmail string

param principalId string

var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2024-03-01' = {
  name: 'rg-trendscout-${environmentName}'
  location: location
  tags: tags
}

output AZURE_RESOURCE_GROUP string = rg.name


module resources 'resources.bicep' = {
  name: 'resources'
  scope: rg
  params: {
    location: location
    environmentName: environmentName
    tags: tags
    budgetEmail: budgetEmail
    principalId: principalId
  }
}

output APPLICATIONINSIGHTS_CONNECTION_STRING string = resources.outputs.appInsightsConnectionString
output AZURE_KEY_VAULT_NAME string = resources.outputs.keyVaultName
output AZURE_STORAGE_ACCOUNT_NAME string = resources.outputs.storageAccountName
output AZURE_OPENAI_ENDPOINT string = resources.outputs.openAiEndpoint
output AZURE_OPENAI_CHAT_DEPLOYMENT string = resources.outputs.chatDeployment

