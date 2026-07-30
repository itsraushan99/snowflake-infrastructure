variable "databases" {
  description = "List of Snowflake databases to create"

  type = list(object({
    name    = string
    comment = optional(string)
  }))
}