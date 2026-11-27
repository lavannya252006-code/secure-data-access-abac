import logging

logging.basicConfig(
    filename="access_audit.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

users = {
    "admin": {
        "department": "IT",
        "clearance": "high",
        "tenant": "all"
    },
    "analyst": {
        "department": "Finance",
        "clearance": "medium",
        "tenant": "company_A"
    },
    "partner": {
        "department": "Sales",
        "clearance": "low",
        "tenant": "company_B"
    }
}

resources = {
    "financial_data": {
        "department": "Finance",
        "tenant": "company_A",
        "classification": "medium"
    },
    "sales_data": {
        "department": "Sales",
        "tenant": "company_B",
        "classification": "low"
    },
    "employee_data": {
        "department": "HR",
        "tenant": "company_A",
        "classification": "high"
    }
}

def check_access(username, resource_name, action, environment):

    user = users.get(username)
    resource = resources.get(resource_name)

    if not user or not resource:
        decision = "DENY"
        reason = "Unknown user or resource"

    elif action not in ["read", "write"]:
        decision = "DENY"
        reason = "Invalid action"

    elif action == "write" and user["clearance"] != "high":
        decision = "DENY"
        reason = "Only high-clearance users can write data"

    elif user["tenant"] != "all" and user["tenant"] != resource["tenant"]:
        decision = "DENY"
        reason = "Tenant mismatch"

    elif user["clearance"] == "low" and resource["classification"] != "low":
        decision = "DENY"
        reason = "Insufficient clearance"

    elif user["clearance"] == "medium" and resource["classification"] == "high":
        decision = "DENY"
        reason = "Insufficient clearance"

    elif user["department"] != resource["department"] and user["tenant"] != "all":
        decision = "DENY"
        reason = "Department mismatch"

    elif environment != "trusted":
        decision = "DENY"
        reason = "Untrusted environment"

    else:
        decision = "ALLOW"
        reason = "Access policy satisfied"

    logging.info(
        f"User={username}, Resource={resource_name}, "
        f"Action={action}, Environment={environment}, "
        f"Decision={decision}, Reason={reason}"
    )

    return decision, reason
