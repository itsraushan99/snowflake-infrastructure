resource "snowflake_table" "table" {

  for_each = {
    for table in var.tables :
    "${table.database}.${table.schema}.${table.name}" => table
  }

  database = each.value.database
  schema   = each.value.schema
  name     = each.value.name

  comment = "Created using Terraform"

  column {
    name = "ID"
    type = "NUMBER"
  }

}