# ADF Linked Services

## ls_mysql_streaming
Connects to on-premise MySQL database.
**Connect via:** Self-Hosted Integration Runtime (shir-streaming-pd)
**Password:** Stored in Key Vault (mysql-password)

## ls_adls_streaming
Connects to ADLS Gen2 storage account.
**Storage Account:** ststreamingpd
**Account Key:** Stored in Key Vault (adls-streaming-key)

## ls_fakestore_api
Connects to Fake Store public API.
**Base URL:** https://fakestoreapi.com
**Authentication:** Anonymous (no key needed)

## ls_keyvault_streaming
Connects to Azure Key Vault to read secrets.
**Key Vault:** kv-streaming-pd
**Authentication:** System Assigned Managed Identity
