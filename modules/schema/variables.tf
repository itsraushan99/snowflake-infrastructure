variable "schemas" {

  description = "List of schemas to create"

  type = list(object({
    database = string
    name     = string
    comment  = optional(string)
  }))

}