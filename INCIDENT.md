LogSentry Incident Summary

1. Incident Overview

LogSentry analysed a generated sample authentication log containing 55 valid login records.

The analysis identified repeated failed login attempts from one IP address, which triggered a suspicious activity alert.

2. What Happened?

The analysis recorded:

- Total login attempts: 55
- Successful logins: 20
- Failed logins: 35
- Invalid records: 0
- Suspicious IP addresses detected: 1

The flagged IP address was "192.168.1.200", with 6 failed login attempts.

3. Timeline

On 3 December 2026, repeated failed login attempts from "192.168.1.200" occurred within a short period.

LogSentry detected the repeated failures because they met the configured threshold of 5 failed attempts within 2 minutes.

4. Potential Impact

Repeated failed login attempts may indicate an attempt to gain unauthorised access to an account.

If this activity occurred on a real system, it could increase the risk of account compromise.

This project uses generated sample logs, so no real system was affected.

5. Security Recommendations

1. Account Lockout: Temporarily lock accounts after a configured number of consecutive failed login attempts.
1. Rate Limiting: Restrict repeated login attempts within a short period.
1. Multi-Factor Authentication (MFA): Require an additional verification step when users sign in.
1. Continuous Monitoring: Regularly review authentication logs and investigate suspicious activity.
1. Alert Notifications: Notify administrators when repeated failed login attempts are detected.

1. Conclusion

LogSentry successfully identified suspicious login activity in the generated sample data.

The project demonstrates how Python can help analyse authentication logs, detect unusual login patterns and generate security alerts.

All analysis was performed using generated sample logs for educational purposes.
