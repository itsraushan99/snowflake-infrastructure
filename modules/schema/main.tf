resource "snowflake_schema" "schema" {

  for_each = {
    for schema in var.schemas :
    "${schema.database}.${schema.name}" => schema
  }

  database = each.value.database
  name     = each.value.name
  comment  = try(each.value.comment, null)

}