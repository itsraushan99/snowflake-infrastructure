locals {

  database_config = yamldecode(file("${path.root}/configs/database.yaml"))

  schema_config = yamldecode(file("${path.root}/configs/schema.yaml"))

  table_config = yamldecode(file("${path.root}/configs/table.yaml"))

}