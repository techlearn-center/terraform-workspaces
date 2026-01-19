#!/usr/bin/env python3
"""
Terraform Workspaces Challenge - Progress Checker
==================================================
Run this script to check your progress on the challenge.

Usage:
    python run.py
"""

import os
import re
import sys

# ANSI colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"
BOLD = "\033[1m"

def check_file_exists(filepath):
    """Check if a file exists."""
    return os.path.exists(filepath)

def check_file_contains(filepath, pattern, is_regex=False):
    """Check if a file contains a pattern."""
    if not os.path.exists(filepath):
        return False
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # Skip commented lines for terraform files
            if filepath.endswith('.tf'):
                lines = content.split('\n')
                uncommented = '\n'.join(
                    line for line in lines
                    if not line.strip().startswith('#')
                )
                content = uncommented
            if is_regex:
                return bool(re.search(pattern, content))
            return pattern in content
    except Exception:
        return False

def print_result(passed, message):
    """Print a check result."""
    if passed:
        print(f"  {GREEN}✓{RESET} {message}")
    else:
        print(f"  {RED}✗{RESET} {message}")
    return passed

def main():
    print(f"\n{BOLD}{BLUE}=" * 60)
    print("         TERRAFORM WORKSPACES - PROGRESS CHECKER")
    print("=" * 60 + RESET + "\n")

    checks = []

    # Provider Configuration
    print(f"{BOLD}Provider Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('providers.tf', 'provider "aws"'),
        "AWS provider configured in providers.tf"
    ))
    checks.append(print_result(
        check_file_contains('providers.tf', 'required_providers'),
        "Required providers block present"
    ))

    # Variables
    print(f"\n{BOLD}Variables Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('variables.tf', 'instance_types'),
        "instance_types variable defined"
    ))
    checks.append(print_result(
        check_file_contains('variables.tf', 'instance_counts'),
        "instance_counts variable defined"
    ))
    checks.append(print_result(
        check_file_contains('variables.tf', 'enable_monitoring'),
        "enable_monitoring variable defined"
    ))
    checks.append(print_result(
        check_file_contains('variables.tf', 'map('),
        "Using map types for environment variables"
    ))

    # Locals
    print(f"\n{BOLD}Locals Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('locals.tf', 'locals'),
        "locals block defined"
    ))
    checks.append(print_result(
        check_file_contains('locals.tf', 'terraform.workspace'),
        "Using terraform.workspace in locals"
    ))

    # EC2 Resources
    print(f"\n{BOLD}EC2 Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('ec2.tf', 'resource "aws_instance"'),
        "aws_instance resource defined"
    ))
    checks.append(print_result(
        check_file_contains('ec2.tf', 'count'),
        "Using count for multiple instances"
    ))
    checks.append(print_result(
        check_file_contains('ec2.tf', 'terraform.workspace'),
        "Using terraform.workspace in EC2"
    ))
    checks.append(print_result(
        check_file_contains('ec2.tf', 'tags'),
        "EC2 instance has tags"
    ))

    # Security Group
    print(f"\n{BOLD}Security Group Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('security.tf', 'resource "aws_security_group"'),
        "aws_security_group resource defined"
    ))
    checks.append(print_result(
        check_file_contains('security.tf', '22'),
        "SSH port 22 configured"
    ))
    checks.append(print_result(
        check_file_contains('security.tf', '80'),
        "HTTP port 80 configured"
    ))

    # Outputs
    print(f"\n{BOLD}Outputs Configuration:{RESET}")
    checks.append(print_result(
        check_file_contains('outputs.tf', 'output "environment"') or
        check_file_contains('outputs.tf', 'output"environment"'),
        "environment output defined"
    ))
    checks.append(print_result(
        check_file_contains('outputs.tf', 'output "instance_ids"') or
        check_file_contains('outputs.tf', 'output"instance_ids"'),
        "instance_ids output defined"
    ))
    checks.append(print_result(
        check_file_contains('outputs.tf', 'output "security_group_id"') or
        check_file_contains('outputs.tf', 'output"security_group_id"'),
        "security_group_id output defined"
    ))

    # Environment files
    print(f"\n{BOLD}Environment Variable Files:{RESET}")
    checks.append(print_result(
        check_file_exists('dev.tfvars'),
        "dev.tfvars exists"
    ))
    checks.append(print_result(
        check_file_exists('staging.tfvars'),
        "staging.tfvars exists"
    ))
    checks.append(print_result(
        check_file_exists('prod.tfvars'),
        "prod.tfvars exists"
    ))

    # Calculate results
    passed = sum(checks)
    total = len(checks)
    percentage = (passed / total) * 100 if total > 0 else 0

    # Print summary
    print(f"\n{BOLD}{'=' * 60}")
    print("              CHALLENGE PROGRESS SUMMARY")
    print("=" * 60 + RESET)
    print(f"\n  Total Checks: {total}")
    print(f"  Passed: {GREEN}{passed}{RESET}")
    print(f"  Failed: {RED}{total - passed}{RESET}")
    print(f"\n  Progress: {BOLD}{percentage:.1f}%{RESET}")

    # Progress bar
    bar_width = 40
    filled = int(bar_width * passed / total) if total > 0 else 0
    bar = "█" * filled + "░" * (bar_width - filled)

    if percentage >= 75:
        color = GREEN
    elif percentage >= 50:
        color = YELLOW
    else:
        color = RED

    print(f"\n  [{color}{bar}{RESET}]")

    # Status message
    if percentage == 100:
        print(f"\n  {GREEN}{BOLD}🎉 Congratulations! All checks passed!{RESET}")
        print(f"  {GREEN}You've mastered Terraform Workspaces!{RESET}")
    elif percentage >= 75:
        print(f"\n  {GREEN}Great progress! Almost there!{RESET}")
    elif percentage >= 50:
        print(f"\n  {YELLOW}Good progress! Keep going!{RESET}")
    else:
        print(f"\n  {YELLOW}Getting started. Check the README for guidance.{RESET}")

    print()

    # Return exit code
    return 0 if percentage >= 75 else 1

if __name__ == "__main__":
    sys.exit(main())
