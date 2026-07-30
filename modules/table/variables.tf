variable "tables" {

  description = "List of tables"

  type = list(object({
    database = string
    schema   = string
    name     = string
  }))

}