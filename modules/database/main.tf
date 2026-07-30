resource "snowflake_database" "database" {

  for_each = {
    for db in var.databases : db.name => db
  }

  name    = each.value.name
  comment = try(each.value.comment, null)

}