output "table_names" {

  value = {
    for k, v in snowflake_table.table :
    k => v.name
  }

}

output "table_fqn" {

  value = {
    for k, v in snowflake_table.table :
    k => v.fully_qualified_name
  }

}