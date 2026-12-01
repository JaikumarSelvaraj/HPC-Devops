                    Terraform - 4 (Module)
                    
Terraform Module Help us
    Reuse Terraform code
    Avoid Duplication
    Organize large Terraform project
    Simplified Infrastructure management

Terraform Modules
    Dev/Test/Prodcution
    
Module -> Reusable Terraform Code

Root Module  -> First -> Child Module
    
Child Module -> 

From root module to will go to Child Module

Child module
    variable.tf
    main.tf
    output.tf

Terrafor-project
    module
        vpc          
    environment
        dev
mkdir -p environment/dev

terraform.tfvars
    
    
    terraform.tfstate -> Tracking file
 
Small Project
 
 Our project will contain:
- 1 AWS VPC
- 1 Public Subnet
- 1 Internet Gateway
- 1 Route Table
- 1 EC2 instance (optional extension)

terraform-module-project/
│
├── main.tf - Call child module - source = "./modules/vpc"
├── provider.tf - AWS Region
├── variables.tf - Declare Variable type
├── outputs.tf  - Retain Output From Child module
├── terraform.tfvars - VARIABLE VALUE
│
└── modules/ (Child_module)
    │
    └── vpc/
        ├── main.tf - CREATE VPC
        ├── variables.tf - Declare Variable type
        └── outputs.tf - Display output
        
Simple Straight Forward Statement
1)Create VPC (Child Module) -> Take varaible (Root module)
-----------------------------------------------------------------------------------------------------------------
terraform-module-project/
│
├── main.tf
├── provider.tf
├── variables.tf
├── outputs.tf
├── terraform.tfvars
│
└── modules/
    │
    └── vpc/
        ├── main.tf
        ├── variables.tf
        └── outputs.tf
		

terraform fmt -recursive
init
validate
plan
apply 
output
destroy
-----------------------------------------------------------------------------------------------------------------