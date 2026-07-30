output "database_names" {

  description = "Created database names"

  value = {
    for k, v in snowflake_database.database :
    k => v.name
  }

}

output "database_fqn" {

  description = "Fully Qualified Database Names"

  value = {
    for k, v in snowflake_database.database :
    k => v.fully_qualified_name
  }

}