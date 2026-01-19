# Terraform Workspaces: Multi-Environment Infrastructure

## Master Dev, Staging, and Production Environments with Terraform

Welcome to the **Terraform Workspaces Challenge**! In real-world DevOps, you never deploy directly to production. You need separate environments for development, testing, and production. This challenge teaches you how to manage multiple environments efficiently using Terraform workspaces.

You'll learn how to:

- Understand the purpose of multiple environments
- Use Terraform workspaces to manage dev/staging/prod
- Configure environment-specific variables
- Implement environment-based resource sizing
- Follow best practices for multi-environment setups

---

## 🚀 Quick Start

> **GitHub Account Required** for grading and submission (Options A & B).
> Don't have one? [Create a free GitHub account](https://github.com/signup) - it's free and essential for any DevOps career!
>
> Option C works without GitHub but you won't get automated grading.

### Step 1: Get the Code

**Option A: Fork (Easiest)**
```bash
# 1. Click "Fork" button on GitHub (top right of this page)
# 2. Clone YOUR fork:
git clone https://github.com/YOUR-USERNAME/terraform-workspaces.git
cd terraform-workspaces
```

**Option B: Clone & Create Your Own Repo**
```bash
# 1. Clone this repo
git clone https://github.com/techlearn-center/terraform-workspaces.git
cd terraform-workspaces

# 2. Remove the original remote
git remote remove origin

# 3. Create a new repo on GitHub (github.com/new)
# 4. Add your new repo as origin
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git push -u origin main
```

**Option C: Clone Only (Practice, No Grading)**
```bash
git clone https://github.com/techlearn-center/terraform-workspaces.git
cd terraform-workspaces
# Note: You won't be able to push or get GitHub Actions grading
```

### Step 2: Choose Your Path

| Path | Best For | Requirements |
|------|----------|--------------|
| **LocalStack** | Learning, no cost | Docker, Terraform |
| **Real AWS** | Production experience | AWS account, Terraform |

### Step 3: Complete the Tasks

```bash
# For LocalStack:
docker-compose up -d
terraform workspace new dev
terraform init

# For Real AWS:
aws configure
terraform workspace new dev
terraform init
```

### Step 4: Check Your Progress

```bash
python run.py                 # Local progress checker
python dashboard.py           # Visual dashboard
```

### Step 5: Submit Your Work

```bash
git add .
git commit -m "Complete terraform-workspaces challenge"
git push origin main
# Check GitHub Actions for your grade!
```

---

## 📚 Table of Contents

1. [Why Multiple Environments?](#why-multiple-environments)
2. [Understanding Workspaces](#understanding-workspaces)
3. [Workspace Commands](#workspace-commands)
4. [Environment-Specific Configuration](#environment-specific-configuration)
5. [Directory Structure vs Workspaces](#directory-structure-vs-workspaces)
6. [Prerequisites](#prerequisites)
7. [Challenge Overview](#challenge-overview)
8. [Tasks](#tasks)
9. [Best Practices](#best-practices)
10. [Troubleshooting](#troubleshooting)

---

## Why Multiple Environments?

### The Problem: Deploying Directly to Production

```
┌─────────────────────────────────────────────────────────────────┐
│              ❌ BAD: Single Environment                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   Developer writes code                                         │
│         │                                                       │
│         ▼                                                       │
│   ┌─────────────┐                                               │
│   │ PRODUCTION  │  ← Direct deployment!                         │
│   │  (Users!)   │                                               │
│   └─────────────┘                                               │
│                                                                 │
│   Problems:                                                     │
│   • Bugs affect real users immediately                          │
│   • No way to test changes safely                               │
│   • Rollbacks are stressful and risky                          │
│   • Database migrations can corrupt data                        │
│   • "It works on my machine" syndrome                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### The Solution: Multiple Environments

```
┌─────────────────────────────────────────────────────────────────┐
│              ✅ GOOD: Multiple Environments                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   Developer writes code                                         │
│         │                                                       │
│         ▼                                                       │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐        │
│   │     DEV     │───▶│   STAGING   │───▶│ PRODUCTION  │        │
│   │ (Experiment)│    │   (Test)    │    │  (Users!)   │        │
│   └─────────────┘    └─────────────┘    └─────────────┘        │
│                                                                 │
│   Benefits:                                                     │
│   • Test changes in dev first                                   │
│   • Validate in staging (prod-like)                            │
│   • Deploy to prod with confidence                             │
│   • Easy rollback if issues found                              │
│   • Team can work in parallel                                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Environment Purposes

```
┌─────────────────────────────────────────────────────────────────┐
│                    ENVIRONMENT PURPOSES                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  🔧 DEVELOPMENT (dev)                                           │
│  ─────────────────────                                          │
│  • For developers to experiment                                 │
│  • Smallest/cheapest resources                                  │
│  • Can be broken and rebuilt frequently                         │
│  • Debug logging enabled                                        │
│  • Sample/fake data                                             │
│                                                                 │
│  🧪 STAGING (staging)                                           │
│  ─────────────────────                                          │
│  • Mirror of production                                         │
│  • Same configuration as prod                                   │
│  • For QA and integration testing                               │
│  • Medium-sized resources                                       │
│  • Anonymized production data                                   │
│                                                                 │
│  🚀 PRODUCTION (prod)                                           │
│  ─────────────────────                                          │
│  • Real users and real data                                     │
│  • Largest/most reliable resources                              │
│  • Strict change control                                        │
│  • Full monitoring and alerting                                 │
│  • Backup and disaster recovery                                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Understanding Workspaces

### What is a Terraform Workspace?

A workspace is an **isolated state environment**. Each workspace has its own state file, allowing you to manage multiple instances of the same infrastructure.

```
┌─────────────────────────────────────────────────────────────────┐
│                    TERRAFORM WORKSPACES                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Same Terraform Code                                            │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  main.tf    variables.tf    outputs.tf                  │   │
│  └─────────────────────────────────────────────────────────┘   │
│         │              │              │                         │
│         ▼              ▼              ▼                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐               │
│  │  Workspace: │ │  Workspace: │ │  Workspace: │               │
│  │     dev     │ │   staging   │ │    prod     │               │
│  ├─────────────┤ ├─────────────┤ ├─────────────┤               │
│  │ State File: │ │ State File: │ │ State File: │               │
│  │terraform.   │ │terraform.   │ │terraform.   │               │
│  │tfstate.d/dev│ │tfstate.d/   │ │tfstate.d/   │               │
│  │             │ │staging      │ │prod         │               │
│  └─────────────┘ └─────────────┘ └─────────────┘               │
│         │              │              │                         │
│         ▼              ▼              ▼                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐               │
│  │ AWS:        │ │ AWS:        │ │ AWS:        │               │
│  │ t2.micro    │ │ t2.small    │ │ t2.large    │               │
│  │ 1 instance  │ │ 2 instances │ │ 3 instances │               │
│  └─────────────┘ └─────────────┘ └─────────────┘               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### State File Location

```
my-terraform-project/
├── main.tf
├── variables.tf
├── outputs.tf
├── terraform.tfstate              # Default workspace state
└── terraform.tfstate.d/
    ├── dev/
    │   └── terraform.tfstate      # Dev workspace state
    ├── staging/
    │   └── terraform.tfstate      # Staging workspace state
    └── prod/
        └── terraform.tfstate      # Prod workspace state
```

### The Current Workspace Variable

Terraform provides `terraform.workspace` to get the current workspace name:

```hcl
# Use workspace name in resource names
resource "aws_instance" "web" {
  ami           = var.ami_id
  instance_type = var.instance_types[terraform.workspace]

  tags = {
    Name        = "web-${terraform.workspace}"
    Environment = terraform.workspace
  }
}

# Output shows environment
output "environment" {
  value = terraform.workspace
}
```

---

## Workspace Commands

### Essential Commands

```bash
# List all workspaces (* marks current)
terraform workspace list
# Output:
#   default
# * dev
#   staging
#   prod

# Create a new workspace
terraform workspace new dev
# Created and switched to workspace "dev"!

# Switch to existing workspace
terraform workspace select staging
# Switched to workspace "staging".

# Show current workspace
terraform workspace show
# dev

# Delete a workspace (must switch away first)
terraform workspace select default
terraform workspace delete dev
# Deleted workspace "dev"!
```

### Workspace Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    WORKSPACE WORKFLOW                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   1. Create workspaces (one-time setup)                         │
│   ─────────────────────────────────────                         │
│   $ terraform workspace new dev                                 │
│   $ terraform workspace new staging                             │
│   $ terraform workspace new prod                                │
│                                                                 │
│   2. Work in dev                                                │
│   ─────────────────                                             │
│   $ terraform workspace select dev                              │
│   $ terraform plan     # Shows changes for DEV                  │
│   $ terraform apply    # Creates DEV resources                  │
│                                                                 │
│   3. Promote to staging                                         │
│   ─────────────────────                                         │
│   $ terraform workspace select staging                          │
│   $ terraform plan     # Shows changes for STAGING              │
│   $ terraform apply    # Creates STAGING resources              │
│                                                                 │
│   4. Deploy to production                                       │
│   ────────────────────────                                      │
│   $ terraform workspace select prod                             │
│   $ terraform plan     # Shows changes for PROD                 │
│   $ terraform apply    # Creates PROD resources                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Environment-Specific Configuration

### Method 1: Maps with Workspace Key

```hcl
# variables.tf
variable "instance_types" {
  description = "Instance type per environment"
  type        = map(string)
  default = {
    dev     = "t2.micro"
    staging = "t2.small"
    prod    = "t2.large"
  }
}

variable "instance_counts" {
  description = "Number of instances per environment"
  type        = map(number)
  default = {
    dev     = 1
    staging = 2
    prod    = 3
  }
}

# main.tf
resource "aws_instance" "web" {
  count         = var.instance_counts[terraform.workspace]
  ami           = data.aws_ami.amazon_linux.id
  instance_type = var.instance_types[terraform.workspace]

  tags = {
    Name        = "web-${terraform.workspace}-${count.index + 1}"
    Environment = terraform.workspace
  }
}
```

### Method 2: Environment-Specific Variable Files

```
project/
├── main.tf
├── variables.tf
├── dev.tfvars
├── staging.tfvars
└── prod.tfvars
```

```hcl
# dev.tfvars
instance_type  = "t2.micro"
instance_count = 1
enable_monitoring = false

# staging.tfvars
instance_type  = "t2.small"
instance_count = 2
enable_monitoring = true

# prod.tfvars
instance_type  = "t2.large"
instance_count = 3
enable_monitoring = true
```

```bash
# Use with workspace
terraform workspace select dev
terraform apply -var-file="${terraform.workspace}.tfvars"

# Or with a script
terraform apply -var-file="$(terraform workspace show).tfvars"
```

### Method 3: Locals with Conditional Logic

```hcl
locals {
  # Environment settings based on workspace
  env_config = {
    dev = {
      instance_type     = "t2.micro"
      instance_count    = 1
      enable_monitoring = false
      backup_retention  = 1
      multi_az          = false
    }
    staging = {
      instance_type     = "t2.small"
      instance_count    = 2
      enable_monitoring = true
      backup_retention  = 7
      multi_az          = false
    }
    prod = {
      instance_type     = "t2.large"
      instance_count    = 3
      enable_monitoring = true
      backup_retention  = 30
      multi_az          = true
    }
  }

  # Get current environment config
  current = local.env_config[terraform.workspace]
}

# Use in resources
resource "aws_instance" "web" {
  count         = local.current.instance_count
  instance_type = local.current.instance_type
  monitoring    = local.current.enable_monitoring
  # ...
}

resource "aws_db_instance" "database" {
  backup_retention_period = local.current.backup_retention
  multi_az               = local.current.multi_az
  # ...
}
```

---

## Directory Structure vs Workspaces

### Two Approaches to Multi-Environment

```
┌─────────────────────────────────────────────────────────────────┐
│            APPROACH 1: TERRAFORM WORKSPACES                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   project/                                                      │
│   ├── main.tf          # Single set of files                    │
│   ├── variables.tf     # Workspace-aware variables              │
│   └── outputs.tf                                                │
│                                                                 │
│   Pros:                          Cons:                          │
│   ✅ DRY - no code duplication   ❌ All envs must be similar    │
│   ✅ Easy to keep in sync        ❌ Easy to apply to wrong env  │
│   ✅ Simple directory structure  ❌ Shared state backend issues │
│                                                                 │
│   Best for: Similar environments, small teams                   │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│            APPROACH 2: DIRECTORY STRUCTURE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   infrastructure/                                               │
│   ├── modules/              # Shared modules                    │
│   │   └── web-server/                                           │
│   ├── environments/                                             │
│   │   ├── dev/              # Dev-specific config               │
│   │   │   ├── main.tf                                           │
│   │   │   └── terraform.tfvars                                  │
│   │   ├── staging/          # Staging-specific config           │
│   │   │   ├── main.tf                                           │
│   │   │   └── terraform.tfvars                                  │
│   │   └── prod/             # Prod-specific config              │
│   │       ├── main.tf                                           │
│   │       └── terraform.tfvars                                  │
│                                                                 │
│   Pros:                          Cons:                          │
│   ✅ Clear separation            ❌ Code duplication             │
│   ✅ Different configs per env   ❌ Must sync changes manually   │
│   ✅ Explicit state isolation    ❌ More complex structure       │
│                                                                 │
│   Best for: Different env needs, large teams, strict isolation  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### When to Use Each

| Use Workspaces When | Use Directory Structure When |
|---------------------|------------------------------|
| Environments are nearly identical | Environments differ significantly |
| Small team (1-5 people) | Large team with env owners |
| Simple infrastructure | Complex infrastructure |
| Rapid iteration needed | Strict change control needed |
| Learning/experimenting | Production enterprise setup |

---

## Prerequisites

### For LocalStack (Free, Local)
- ✅ Docker and Docker Compose installed
- ✅ Terraform CLI installed (v1.0+)
- ✅ Python 3 (for dashboard and run.py)
- ❌ No AWS account needed

### For Real AWS
- ✅ AWS Account ([Sign up free](https://aws.amazon.com/free/))
- ✅ AWS CLI installed and configured
- ✅ Terraform CLI installed (v1.0+)
- ❌ Docker NOT required

### Helpful Background
- 📖 Completed [terraform-basics](https://github.com/techlearn-center/terraform-basics)
- 📖 Completed [terraform-remote-state](https://github.com/techlearn-center/terraform-remote-state)
- 📖 Basic understanding of AWS EC2

---

## Challenge Overview

### Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    CHALLENGE ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  You'll create a web application infrastructure that scales     │
│  differently per environment:                                   │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                     DEV Environment                       │  │
│  │  ┌─────────┐                                              │  │
│  │  │t2.micro │  1 instance, no monitoring, minimal cost    │  │
│  │  └─────────┘                                              │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                   STAGING Environment                     │  │
│  │  ┌─────────┐  ┌─────────┐                                │  │
│  │  │t2.small │  │t2.small │  2 instances, monitoring on    │  │
│  │  └─────────┘  └─────────┘                                │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    PROD Environment                       │  │
│  │  ┌─────────┐  ┌─────────┐  ┌─────────┐                   │  │
│  │  │t2.large │  │t2.large │  │t2.large │  3 instances,     │  │
│  │  └─────────┘  └─────────┘  └─────────┘  full monitoring  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Directory Structure

```
terraform-workspaces/
├── docker-compose.yml       # LocalStack for local testing
├── README.md               # This file
├── run.py                  # Progress checker
├── dashboard.py            # Visual dashboard
├── main.tf                 # Main Terraform configuration (TODO)
├── variables.tf            # Variables with environment maps (TODO)
├── outputs.tf              # Outputs (TODO)
├── providers.tf            # Provider configuration (TODO)
├── locals.tf               # Local values (TODO)
├── ec2.tf                  # EC2 instances (TODO)
├── security.tf             # Security groups (TODO)
├── dev.tfvars              # Dev-specific values
├── staging.tfvars          # Staging-specific values
├── prod.tfvars             # Production-specific values
└── solutions/              # Complete solutions
```

---

## Tasks

### Task 1: Set Up Provider and Variables

Configure the AWS provider and create environment-specific variable maps.

**Files to complete:**
- `providers.tf` - AWS provider configuration
- `variables.tf` - Environment variable maps

**Requirements:**
1. Configure AWS provider (LocalStack compatible)
2. Create `instance_types` map for each environment
3. Create `instance_counts` map for each environment
4. Create `enable_monitoring` map for each environment

```bash
# Create workspaces
terraform workspace new dev
terraform workspace new staging
terraform workspace new prod

# Initialize
terraform init
```

---

### Task 2: Create Environment-Aware Resources

Create EC2 instances that scale based on the current workspace.

**Files to complete:**
- `ec2.tf` - EC2 instances with workspace-based configuration
- `security.tf` - Security group for SSH and HTTP

**Requirements:**
1. Use `terraform.workspace` to determine instance count
2. Tag all resources with the environment name
3. Create security group allowing SSH (22) and HTTP (80)
4. Use count or for_each for multiple instances

```bash
# Test in dev first
terraform workspace select dev
terraform plan
terraform apply
```

---

### Task 3: Add Environment-Specific Outputs

Create outputs that show environment-specific information.

**Files to complete:**
- `outputs.tf` - Environment-aware outputs
- `locals.tf` - Local values for environment config

**Requirements:**
1. Output current environment name
2. Output instance IDs and IPs
3. Output environment-specific configuration summary
4. Create locals block for cleaner configuration

---

### Task 4: Deploy to All Environments

Deploy to all three environments and verify the differences.

```bash
# Deploy to dev
terraform workspace select dev
terraform apply -auto-approve

# Deploy to staging
terraform workspace select staging
terraform apply -auto-approve

# Deploy to prod
terraform workspace select prod
terraform apply -auto-approve

# List all resources
terraform workspace select dev && terraform state list
terraform workspace select staging && terraform state list
terraform workspace select prod && terraform state list
```

---

### Task 5: Clean Up

Destroy resources in each environment (important for AWS costs!).

```bash
# Destroy in reverse order
terraform workspace select prod
terraform destroy -auto-approve

terraform workspace select staging
terraform destroy -auto-approve

terraform workspace select dev
terraform destroy -auto-approve
```

---

## Getting Started

### Step 1: Start LocalStack (if using)

```bash
# Start the local AWS environment
docker-compose up -d

# Verify it's running
docker-compose ps
```

### Step 2: Create Workspaces

```bash
# Create all three workspaces
terraform workspace new dev
terraform workspace new staging
terraform workspace new prod

# Verify workspaces
terraform workspace list
```

### Step 3: Work in Dev Environment

```bash
# Switch to dev
terraform workspace select dev

# Show current workspace
terraform workspace show
# Output: dev

# Initialize and apply
terraform init
terraform plan
terraform apply
```

### Step 4: Promote to Other Environments

```bash
# Test in staging
terraform workspace select staging
terraform apply

# Then production
terraform workspace select prod
terraform apply
```

### Step 5: Check Your Progress

```bash
python run.py
```

---

## How Grading Works

### Local Progress Checker (`run.py`)

```bash
python run.py
```

### GitHub Actions (Automated Grading)

| Component | Points | Requirements |
|-----------|--------|--------------|
| Provider Config | 2 | AWS provider configured |
| Variables | 4 | instance_types, instance_counts, enable_monitoring maps |
| EC2 Resources | 4 | Instance resource, workspace-based count, tags |
| Security Group | 3 | SG resource, SSH rule, HTTP rule |
| Outputs | 3 | Environment, instance IDs, summary |
| Locals | 2 | Environment config local |
| Workspace Files | 3 | dev.tfvars, staging.tfvars, prod.tfvars |
| **Total** | **21** | **75% needed to pass** |

---

## Best Practices

### 1. Always Check Your Workspace

```bash
# Before any terraform command, verify workspace!
terraform workspace show

# Add to your shell prompt
export PS1='[\$(terraform workspace show 2>/dev/null || echo "no-tf")] \w $ '
```

### 2. Use Consistent Naming

```hcl
# Good: Include environment in all names
resource "aws_instance" "web" {
  tags = {
    Name        = "web-${terraform.workspace}"
    Environment = terraform.workspace
    ManagedBy   = "terraform"
  }
}

# Bad: No environment indicator
resource "aws_instance" "web" {
  tags = {
    Name = "web-server"  # Which environment?!
  }
}
```

### 3. Protect Production

```hcl
# Add confirmation for production changes
resource "aws_instance" "web" {
  count = var.instance_counts[terraform.workspace]

  lifecycle {
    # Prevent accidental destruction in prod
    prevent_destroy = terraform.workspace == "prod" ? true : false
  }
}
```

### 4. Use Remote State per Workspace

```hcl
# backend.tf
terraform {
  backend "s3" {
    bucket = "my-terraform-state"
    key    = "workspaces/terraform.tfstate"
    region = "us-east-1"

    # Each workspace gets its own state file
    # s3://my-terraform-state/env:/dev/workspaces/terraform.tfstate
    # s3://my-terraform-state/env:/staging/workspaces/terraform.tfstate
    # s3://my-terraform-state/env:/prod/workspaces/terraform.tfstate
  }
}
```

### 5. Document Environment Differences

```hcl
# variables.tf
variable "instance_types" {
  description = <<-EOT
    Instance types per environment:
    - dev: t2.micro (minimal cost for development)
    - staging: t2.small (testing with moderate resources)
    - prod: t2.large (production workload capacity)
  EOT
  type = map(string)
  default = {
    dev     = "t2.micro"
    staging = "t2.small"
    prod    = "t2.large"
  }
}
```

---

## Troubleshooting

### Wrong Workspace Applied

```bash
# Check current workspace
terraform workspace show

# If resources were created in wrong workspace:
terraform destroy  # In wrong workspace
terraform workspace select correct-workspace
terraform apply    # In correct workspace
```

### Workspace Doesn't Exist

```bash
# Error: workspace "dev" doesn't exist
terraform workspace new dev
terraform workspace select dev
```

### State Lock Issues

```bash
# If state is locked from failed operation
terraform force-unlock LOCK_ID
```

### LocalStack Connection Issues

```bash
# Restart LocalStack
docker-compose down
docker-compose up -d

# Check logs
docker-compose logs localstack
```

---

## Next Steps

After completing this challenge:

1. **Terraform State Migration**
   - [terraform-state-migration](https://github.com/techlearn-center/terraform-state-migration)
   - Learn to migrate between backends

2. **Advanced IAM**
   - [aws-iam-advanced](https://github.com/techlearn-center/aws-iam-advanced)
   - Roles, assume role, cross-account

3. **CI/CD Integration**
   - [cicd-pipeline](https://github.com/techlearn-center/cicd-pipeline)
   - Automate Terraform in pipelines

---

## Resources

- [Terraform Workspaces Documentation](https://developer.hashicorp.com/terraform/language/state/workspaces)
- [Managing Multiple Environments](https://developer.hashicorp.com/terraform/tutorials/modules/organize-configuration)
- [Workspace Best Practices](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/best-practices)

---

## License

This challenge is part of the TechLearn Center curriculum.
Free to use for educational purposes.

---

**Happy Multi-Environment Terraforming! 🏗️**

*Remember: Always check your workspace before applying!*
