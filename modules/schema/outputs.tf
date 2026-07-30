output "schema_names" {

  value = {
    for k, v in snowflake_schema.schema :
    k => v.name
  }

}

output "schema_fqn" {

  value = {
    for k, v in snowflake_schema.schema :
    k => v.fully_qualified_name
  }

}