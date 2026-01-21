# Troubleshooting: Support Tickets Project

## Simulated Errors

1. **Wrong Password**
   - Python script failed with `1045 Access denied`.
   - Fixed by updating MySQL password to match Python script.

2. **Permission Denied**
   - Revoked INSERT permissions for `support_user`.
   - Python script failed to insert tickets.
   - Fixed by re-granting SELECT, INSERT, UPDATE permissions.

3. **MySQL Service Stopped**
   - Script failed with `Can't connect to local MySQL server`.
   - Fixed by starting MySQL service: `sudo systemctl start mysqld`.

## Lessons Learned

- Importance of syncing DB credentials with applications
- How to troubleshoot user permissions
- Using MySQL logs and Linux commands to fix issues
- Creating realistic cloud support scenarios
