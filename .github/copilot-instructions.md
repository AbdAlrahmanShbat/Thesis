<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# SQL Injection Security Education Project

## Project Context

This is a comprehensive educational project demonstrating SQL injection vulnerabilities and prevention mechanisms. Two parallel Flask applications showcase vulnerable vs. protected implementations.

- **Vulnerable App**: `vulnerable_app/app.py` (Port 5000)
- **Protected App**: `protected_app/app.py` (Port 5001)

## Codebase Guidelines

### When Analyzing Code
1. Identify vulnerable SQL query patterns
2. Explain the specific vulnerability
3. Provide attack examples
4. Suggest protected alternatives
5. Reference OWASP/CWE standards

### When Suggesting Improvements
1. Recommend ORM or parameterized queries
2. Add input validation
3. Explain security implications
4. Provide working code examples
5. Keep educational value intact

### Do's
- ✅ Help improve security implementations
- ✅ Explain vulnerabilities clearly
- ✅ Provide educational content
- ✅ Reference security standards
- ✅ Support thesis project work

### Don'ts
- ❌ Create actual attack tools
- ❌ Help exploit systems you don't own
- ❌ Provide code for malicious purposes
- ❌ Remove educational value of vulnerable code

## File Organization

- `/vulnerable_app/` - Intentionally vulnerable Flask application
- `/protected_app/` - Production-ready secure implementation
- `/database/` - Database initialization scripts
- `/docs/` - Comprehensive security guide and documentation
- `/.github/sql-injection.agent.md` - Custom SQL Injection Security agent

## Key Concepts to Remember

1. **String Concatenation Risk**: Never build SQL queries with string concatenation
2. **ORM Benefits**: SQLAlchemy automatically parameterizes queries
3. **Input Validation**: Always validate type, length, and format
4. **Type Casting**: Force input to expected types early
5. **Least Privilege**: Database users need minimal permissions

## Testing Workflow

1. Install dependencies: `pip install -r requirements.txt`
2. Initialize databases: `python database/init_db.py`
3. Run vulnerable app: `cd vulnerable_app && python app.py`
4. Run protected app: `cd protected_app && python app.py`
5. Test payloads and compare implementations

## Supported Technologies

- **Python**: Flask, SQLAlchemy, SQLite
- **Security Concepts**: SQL Injection, Parameterized Queries, ORM, Input Validation
- **Standards**: OWASP Top 10, CWE-89, NIST Cybersecurity Framework

## Documentation References

- `/docs/GUIDE.md` - Complete security guide with attack demonstrations
- `/README.md` - Project overview and quick start guide
- `/sql_injection_agent/.agent.md` - Detailed security assistant prompt

