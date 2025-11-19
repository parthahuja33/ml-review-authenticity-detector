# Security Policy

## Supported Versions

We release patches for security vulnerabilities for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 2.x.x   | :white_check_mark: |
| 1.x.x   | :x:                |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take the security of Fake Review Detection API seriously. If you believe you have found a security vulnerability, please report it to us as described below.

### Please Do Not

- **Do not** open a public GitHub issue for security vulnerabilities
- **Do not** disclose the vulnerability publicly until it has been addressed

### Please Do

1. **Email** your findings to: security@your-domain.com
2. **Include** the following information:
   - Type of issue (e.g., buffer overflow, SQL injection, cross-site scripting, etc.)
   - Full paths of source file(s) related to the manifestation of the issue
   - The location of the affected source code (tag/branch/commit or direct URL)
   - Any special configuration required to reproduce the issue
   - Step-by-step instructions to reproduce the issue
   - Proof-of-concept or exploit code (if possible)
   - Impact of the issue, including how an attacker might exploit it

### What to Expect

- **Acknowledgment**: We will acknowledge receipt of your vulnerability report within 48 hours
- **Updates**: We will send you regular updates about our progress
- **Fix Timeline**: We aim to patch critical vulnerabilities within 7 days
- **Credit**: We will credit you for the discovery (unless you prefer to remain anonymous)
- **CVE**: For significant vulnerabilities, we will request a CVE identifier

## Security Best Practices

### For Developers

1. **Dependencies**
   - Keep all dependencies up to date
   - Use `safety check` to scan for known vulnerabilities
   - Review dependency security advisories regularly

2. **Authentication**
   - Never commit secrets or API keys
   - Use strong, unique passwords for admin accounts
   - Rotate JWT secret keys regularly
   - Enable 2FA for production systems

3. **Input Validation**
   - Always validate user input
   - Use Pydantic models for request validation
   - Sanitize data before database operations
   - Implement rate limiting on endpoints

4. **Database Security**
   - Use parameterized queries (already implemented)
   - Never log sensitive data
   - Implement proper access controls
   - Regular backups with encryption

### For Deployers

1. **Environment**
   - Set `DEBUG=False` in production
   - Use strong, randomly generated `SECRET_KEY`
   - Change default admin credentials immediately
   - Store secrets in environment variables or secret management services

2. **Network Security**
   - Use HTTPS only (TLS 1.2+)
   - Configure proper CORS settings
   - Implement rate limiting
   - Use a Web Application Firewall (WAF)

3. **Monitoring**
   - Enable logging for security events
   - Monitor for suspicious activities
   - Set up alerts for authentication failures
   - Regular security audits

## Known Security Considerations

### JWT Tokens
- **Issue**: Tokens are valid until expiration (30 minutes)
- **Mitigation**: Keep expiration time short, consider implementing token refresh
- **Status**: Working as designed

### SQLite in Production
- **Issue**: SQLite has limited concurrent write capability
- **Mitigation**: Consider migrating to PostgreSQL for production
- **Status**: Documented limitation

### CORS Configuration
- **Issue**: Default configuration allows all origins (`allow_origins=["*"]`)
- **Mitigation**: Configure specific allowed origins in production
- **Status**: Must be configured by deployer

## Security Features

✅ **Implemented**
- Password hashing with bcrypt (cost factor: 12)
- JWT-based authentication
- Input validation with Pydantic
- Parameterized SQL queries (SQL injection protection)
- CORS middleware
- Security headers

🔄 **Planned**
- Rate limiting
- Account lockout after failed login attempts
- Security headers middleware (HSTS, CSP, etc.)
- Request signing for webhook callbacks
- Audit logging

## Vulnerability Disclosure Timeline

When we receive a security vulnerability report:

1. **Day 0**: Acknowledge receipt
2. **Day 1-3**: Verify and assess severity
3. **Day 4-7**: Develop and test fix
4. **Day 7-14**: Release patch and advisory
5. **Day 14+**: Public disclosure (coordinated with reporter)

## Security Checklist for Production

- [ ] Change default admin credentials
- [ ] Set strong SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Enable HTTPS only
- [ ] Configure specific CORS origins
- [ ] Implement rate limiting
- [ ] Set up monitoring and alerting
- [ ] Regular dependency updates
- [ ] Implement backup strategy
- [ ] Enable security headers
- [ ] Use environment variables for secrets
- [ ] Implement logging for security events
- [ ] Regular security audits
- [ ] Incident response plan

## Security Tools

We recommend using the following tools:

```bash
# Dependency vulnerability scanning
safety check

# Static security analysis
bandit -r app/

# Dependency audit
pip-audit

# Security linting
flake8 --select=S app/
```

## Contact

For security concerns, please contact:
- **Email**: security@your-domain.com
- **PGP Key**: [Your PGP public key fingerprint]

## Hall of Fame

We would like to thank the following security researchers for responsibly disclosing vulnerabilities:

<!-- Security researchers who have reported vulnerabilities will be listed here -->

---

**Last Updated**: November 2025

