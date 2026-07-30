variable "organization_name" {
  description = "Snowflake Organization Name"
  type        = string
}

variable "account_name" {
  description = "Snowflake Account Name"
  type        = string
}

variable "user" {
  description = "Snowflake Username"
  type        = string
}

variable "password" {
  description = "Snowflake Password"
  type        = string
  sensitive   = true
}

variable "role" {
  description = "Snowflake Role"
  type        = string
}

variable "warehouse" {
  description = "Snowflake Warehouse"
  type        = string
}