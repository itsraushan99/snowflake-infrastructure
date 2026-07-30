module "database" {
  source = "./modules/database"

  databases = local.database_config.databases
}

module "schema" {
  source = "./modules/schema"

  schemas = local.schema_config.schemas

  depends_on = [
    module.database
  ]
}

module "table" {
  source = "./modules/table"

  tables = local.table_config.tables

  depends_on = [
    module.schema
  ]
}