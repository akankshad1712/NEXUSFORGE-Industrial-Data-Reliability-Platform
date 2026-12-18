resource "azurerm_resource_group" "platform" {
  name = var.resource_group_name
  location = var.location
  tags = { project = "NEXUSFORGE", environment = var.environment, owner = "Akanksha Deshmukh" }
}
resource "azurerm_storage_account" "raw" {
  name = "nexusforgeraw${replace(var.environment, "-", "")}"
  resource_group_name = azurerm_resource_group.platform.name
  location = azurerm_resource_group.platform.location
  account_tier = "Standard"
  account_replication_type = "LRS"
  min_tls_version = "TLS1_2"
  allow_nested_items_to_be_public = false
}
resource "azurerm_storage_container" "ingestion" {
  name = "raw-ingestion"
  storage_account_name = azurerm_storage_account.raw.name
  container_access_type = "private"
}
