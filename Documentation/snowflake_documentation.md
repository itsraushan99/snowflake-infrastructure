<!-- BEGIN_TF_DOCS -->


## Requirements

## Requirements

| Name | Version |
| ---- | ------- |
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.15.0 |
| <a name="requirement_snowflake"></a> [snowflake](#requirement\_snowflake) | ~> 2.18 |

## Providers

## Providers

No providers.

## Modules

## Modules

| Name | Source | Version |
| ---- | ------ | ------- |
| <a name="module_database"></a> [database](#module\_database) | ./modules/database | n/a |
| <a name="module_schema"></a> [schema](#module\_schema) | ./modules/schema | n/a |
| <a name="module_table"></a> [table](#module\_table) | ./modules/table | n/a |

## Resources

## Resources

No resources.

## Inputs

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_account_name"></a> [account\_name](#input\_account\_name) | Snowflake Account Name | `string` | n/a | yes |
| <a name="input_organization_name"></a> [organization\_name](#input\_organization\_name) | Snowflake Organization Name | `string` | n/a | yes |
| <a name="input_password"></a> [password](#input\_password) | Snowflake Password | `string` | n/a | yes |
| <a name="input_role"></a> [role](#input\_role) | Snowflake Role | `string` | n/a | yes |
| <a name="input_user"></a> [user](#input\_user) | Snowflake Username | `string` | n/a | yes |
| <a name="input_warehouse"></a> [warehouse](#input\_warehouse) | Snowflake Warehouse | `string` | n/a | yes |

## Outputs

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_database_config"></a> [database\_config](#output\_database\_config) | n/a |
| <a name="output_schema_config"></a> [schema\_config](#output\_schema\_config) | n/a |
| <a name="output_table_config"></a> [table\_config](#output\_table\_config) | n/a |
<!-- END_TF_DOCS -->