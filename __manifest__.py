{
    "name": "Approvals Delivered to Department",
    "version": "1.0",
    "depends": ["approvals"],  # Ensure approvals is fully loaded first
    "author": "Samiullah Bhatti",
    "category": "Approvals",
    "summary": "Adds final Delivered to Department stage in Approvals workflow",
    "data": ["views/approval_request_views.xml"],
    "installable": True,
    "application": False,
    "auto_install": False,
}
