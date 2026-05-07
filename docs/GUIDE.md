# SQL Injection Detection and Prevention - Complete Guide

## Table of Contents
1. [Project Overview](#overview)
2. [SQL Injection Basics](#basics)
3. [Attack Demonstrations](#attacks)
4. [Protection Mechanisms](#protection)
5. [Setup Instructions](#setup)
6. [Testing Guide](#testing)
7. [Key Takeaways](#takeaways)

---

## Overview {#overview}

This project provides a comprehensive educational demonstration of SQL injection vulnerabilities and their prevention. It includes:

- **Vulnerable Application**: Raw SQL queries susceptible to injection attacks
- **Protected Application**: Production-ready security implementations
- **Interactive Examples**: Test SQL injection payloads in real-time
- **Educational Documentation**: Learn attack vectors and defenses

### Thesis Applications
- Perfect for cybersecurity education and certifications
- Demonstrates OWASP Top 10 - A3:2021 Injection
- Real-world attack scenarios vs. defensive patterns
- Practical understanding of database security

---

## SQL Injection Basics {#basics}

### What is SQL Injection?

SQL injection is a code injection attack where an attacker inserts SQL code into input fields to manipulate database queries.

**Vulnerable Code Example:**
```python
username = request.json.get('username')
password = request.json.get('password')

# ❌ VULNERABLE - String concatenation
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

**Attack Payload:**
```
username: admin' --
password: anything

# Results in query:
# SELECT * FROM users WHERE username = 'admin' --' AND password = 'anything'
# The -- comments out the password check!
```

### Attack Types

#### 1. **Authentication Bypass**
- Bypasses login validation
- Grants unauthorized access
- Example: `' OR '1'='1`

#### 2. **Data Extraction**
- Extracts sensitive data
- Uses UNION-based injection
- Example: `' UNION SELECT password FROM users --`

#### 3. **Data Modification**
- Modifies or deletes data
- Uses UPDATE/DELETE statements
- Example: `1; DROP TABLE users; --`

#### 4. **Blind SQL Injection**
- No visible output
- Time-based or boolean-based
- Requires creative extraction methods

---

## Attack Demonstrations {#attacks}

### Vulnerable Application Attacks

Access the vulnerable app at: `http://localhost:5000`

#### Attack 1: Authentication Bypass

**Target**: Login form

**Payload**:
```
Username: admin' --
Password: (any value)
```

**How it works**:
```sql
-- Original query:
SELECT * FROM users WHERE username = 'admin' --' AND password = 'anything'

-- The -- comment removes the password check
-- Result: Admin logs in without password
```

#### Attack 2: Data Extraction via LIKE Injection

**Target**: Search Users form

**Payload**:
```
Search term: %' OR '1'='1
```

**How it works**:
```sql
-- Original query:
SELECT * FROM users WHERE username LIKE '%' OR '1'='1'

-- The OR '1'='1' is always true
-- Result: Returns all users regardless of search term
```

#### Attack 3: Destructive Query

**Target**: Delete User form

**Payload**:
```
User ID: 1 OR 1=1
```

**How it works**:
```sql
-- Original query:
DELETE FROM users WHERE id = 1 OR 1=1

-- The OR 1=1 is always true
-- Result: DELETES ALL USERS!
```

### Common Payloads

| Category | Payload | Purpose |
|----------|---------|---------|
| Bypass | `' OR '1'='1` | Authentication bypass |
| Bypass | `admin' --` | Comment out password check |
| Extraction | `%' OR 1=1 --` | Return all data |
| Extraction | `' UNION SELECT password FROM users --` | Extract passwords |
| Destructive | `1; DROP TABLE users; --` | Delete entire table |
| Destructive | `'; DELETE FROM users; --` | Empty table |

---

## Protection Mechanisms {#protection}

### Strategy 1: ORM (Object-Relational Mapping)

**SQLAlchemy ORM** automatically parameterizes queries.

```python
# ✅ PROTECTED - ORM handles parameterization
user = User.query.filter_by(username=username, password=password).first()
```

**Why it works**:
- Separates code from data
- Data is never interpreted as SQL
- Type-safe queries

### Strategy 2: Parameterized Queries

Use placeholders instead of string concatenation.

```python
# ✅ PROTECTED - Parameterized query
query = text("SELECT * FROM users WHERE username = :username")
result = db.session.execute(query, {"username": username})
```

**Why it works**:
- SQL structure is fixed
- User input is treated as data only
- Database driver handles escaping

### Strategy 3: Input Validation

Validate and sanitize user input before processing.

```python
def validate_input(input_str, max_length=100):
    if not isinstance(input_str, str):
        return False, "Invalid type"
    if len(input_str) > max_length:
        return False, "Too long"
    return True, None

# Validate before using
is_valid, error = validate_input(search_term)
if not is_valid:
    return error_response
```

**Why it works**:
- Rejects malicious input early
- Enforces data type constraints
- Prevents bypass attempts

### Strategy 4: Type Casting

Force input to expected data type.

```python
# ❌ VULNERABLE
query = f"DELETE FROM users WHERE id = {user_id}"

# ✅ PROTECTED - Type cast to int
user_id = int(user_id)  # Raises exception if not numeric
query = f"DELETE FROM users WHERE id = {user_id}"
```

**Why it works**:
- Numeric fields reject string injection
- Type errors are caught early
- Data integrity maintained

### Strategy 5: Principle of Least Privilege

Database user account has minimal required permissions.

```sql
-- ✅ PROTECTED - Limited permissions
CREATE USER 'app_user'@'localhost' IDENTIFIED BY 'password';
GRANT SELECT, INSERT, UPDATE ON database.* TO 'app_user'@'localhost';
-- No DROP, CREATE, ALTER, DELETE on other tables
```

**Why it works**:
- Limits damage if injection occurs
- Prevents database structure changes
- Constrains attacker capabilities

---

## Setup Instructions {#setup}

### Prerequisites
- Python 3.8+
- pip package manager
- Git (optional)

### Installation Steps

1. **Clone or extract the project**
```bash
cd sql-injection-demo
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Initialize databases**
```bash
python database/init_db.py
```

5. **Run the applications**

Terminal 1 - Vulnerable app:
```bash
cd vulnerable_app
python app.py
# Access at http://localhost:5000
```

Terminal 2 - Protected app:
```bash
cd protected_app
python app.py
# Access at http://localhost:5001
```

---

## Testing Guide {#testing}

### Phase 1: Vulnerable App Testing

1. Navigate to `http://localhost:5000`
2. Try the attack payloads listed above
3. Observe the SQL queries being executed
4. Note the security implications

### Phase 2: Protected App Testing

1. Navigate to `http://localhost:5001`
2. Attempt the same payloads
3. Observe how they're handled safely
4. Study the protection mechanisms used

### Phase 3: Comparative Analysis

| Aspect | Vulnerable | Protected |
|--------|-----------|-----------|
| Query Method | String concatenation | ORM / Parameterized |
| Input Validation | None | Type checking + length limits |
| Error Messages | Detailed (shows SQL) | Generic (for security) |
| LIKE Injection | Exploitable | Safe |
| Authentication Bypass | Possible | Impossible |
| Destructive Queries | Allowed | Type-validated |

---

## Key Takeaways {#takeaways}

### For Your Thesis

1. **Never concatenate user input into SQL queries**
   - Always use parameterized queries or ORM
   - Separates code from data fundamentally

2. **Defense in Depth**
   - Combine multiple protection layers
   - Each layer catches different attack types
   - Reduces overall risk significantly

3. **ORM vs Raw SQL**
   - ORMs provide automatic protection
   - Raw SQL requires careful parameterization
   - Both can be secure with proper implementation

4. **Input Validation is Essential**
   - First line of defense
   - Rejects attacks before reaching database
   - Provides better user feedback

5. **Least Privilege Principle**
   - Database users need minimal permissions
   - Limits damage from successful attacks
   - Often overlooked but critical

### Security Checklist

- [ ] Use ORM or parameterized queries
- [ ] Validate input type and length
- [ ] Never show detailed error messages to users
- [ ] Implement least privilege database access
- [ ] Log and monitor SQL queries
- [ ] Use prepared statements
- [ ] Escape special characters (defense layer)
- [ ] Implement rate limiting on login attempts
- [ ] Use Web Application Firewall (WAF)
- [ ] Regular security audits and penetration testing

### Real-World Impact

**SQL Injection consequences:**
- Data breaches (millions of records stolen)
- Identity theft
- Financial fraud
- Reputation damage
- Legal liability (GDPR, CCPA fines)
- Loss of customer trust

**Prevention ROI:**
- Prevents 90%+ of web application attacks
- Minimal performance overhead
- Improved code maintainability
- Better developer experience

---

## Additional Resources

### OWASP References
- OWASP Top 10 2021 - A03:2021 Injection
- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- SQL Injection Prevention Cheat Sheet

### CWE References
- CWE-89: Improper Neutralization of Special Elements used in an SQL Command
- CWE-564: SQL Injection: Hibernate

### Best Practices
- Always update dependencies
- Use code review processes
- Implement automated security testing
- Conduct regular penetration tests
- Stay informed about new vulnerabilities

---

## Conclusion

SQL injection remains one of the most critical web application vulnerabilities. Understanding both the attack vectors and defense mechanisms is essential for:

- Security professionals
- Developers building secure applications
- Students learning cybersecurity
- Thesis projects on application security

This demonstration project provides hands-on experience with both vulnerable and protected implementations, making it ideal for educational purposes and thesis work.

