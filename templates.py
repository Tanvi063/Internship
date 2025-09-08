"""
DocVault-style HTML templates for the invite demo application
"""

def get_docvault_style():
    return """
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
        }
        .left-panel {
            background: #2c3e50;
            width: 500px;
            padding: 60px 40px;
            color: white;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .logo {
            display: flex;
            align-items: center;
            margin-bottom: 40px;
        }
        .logo-icon {
            background: #3498db;
            width: 40px;
            height: 40px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 12px;
            font-size: 20px;
        }
        .logo-text {
            font-size: 24px;
            font-weight: 600;
        }
        .main-title {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 16px;
            line-height: 1.2;
        }
        .subtitle {
            font-size: 18px;
            opacity: 0.9;
            margin-bottom: 40px;
        }
        .feature {
            display: flex;
            align-items: flex-start;
            margin-bottom: 24px;
        }
        .feature-icon {
            background: rgba(52, 152, 219, 0.2);
            width: 32px;
            height: 32px;
            border-radius: 6px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 16px;
            flex-shrink: 0;
        }
        .feature-content h4 {
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 4px;
        }
        .feature-content p {
            font-size: 14px;
            opacity: 0.8;
        }
        .right-panel {
            flex: 1;
            background: white;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 40px;
        }
        .form-container {
            width: 100%;
            max-width: 400px;
        }
        .nav-tabs {
            display: flex;
            margin-bottom: 32px;
            border-bottom: 1px solid #e1e5e9;
        }
        .nav-tab {
            flex: 1;
            padding: 12px 16px;
            text-align: center;
            background: none;
            border: none;
            cursor: pointer;
            font-size: 14px;
            color: #6c757d;
            border-bottom: 2px solid transparent;
        }
        .nav-tab.active {
            color: #3498db;
            border-bottom-color: #3498db;
        }
        .form-title {
            font-size: 24px;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 8px;
        }
        .form-subtitle {
            color: #6c757d;
            margin-bottom: 32px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        .form-label {
            display: block;
            font-size: 14px;
            font-weight: 500;
            color: #374151;
            margin-bottom: 6px;
        }
        .form-input {
            width: 100%;
            padding: 12px 16px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.2s;
        }
        .form-input:focus {
            outline: none;
            border-color: #3498db;
            box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.1);
        }
        .btn-primary {
            width: 100%;
            background: #3498db;
            color: white;
            border: none;
            padding: 14px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: background 0.2s;
        }
        .btn-primary:hover {
            background: #2980b9;
        }
        .btn-secondary {
            background: #6c757d;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            font-size: 14px;
            cursor: pointer;
            text-decoration: none;
            display: inline-block;
            margin: 5px;
        }
        .alert {
            padding: 12px 16px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        .alert-success {
            background: #d1fae5;
            color: #065f46;
            border: 1px solid #a7f3d0;
        }
        .alert-error {
            background: #fee2e2;
            color: #991b1b;
            border: 1px solid #fca5a5;
        }
        .text-center { text-align: center; }
        .mt-4 { margin-top: 24px; }
        .invite-display {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 16px;
            margin: 16px 0;
        }
        .org-id-display {
            font-family: 'Courier New', monospace;
            font-size: 18px;
            font-weight: bold;
            color: #2563eb;
            background: #eff6ff;
            padding: 8px 12px;
            border-radius: 6px;
            text-align: center;
            margin: 12px 0;
        }
    </style>
    """

def home_template():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>DocVault - Enterprise Document Management</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Enterprise Document Management</h1>
            <p class="subtitle">Secure, AI-powered document management for organizations</p>
            
            <div class="feature">
                <div class="feature-icon">🏢</div>
                <div class="feature-content">
                    <h4>Organization-First</h4>
                    <p>Built for teams with role-based access control</p>
                </div>
            </div>
            
            <div class="feature">
                <div class="feature-icon">🤖</div>
                <div class="feature-content">
                    <h4>AI-Powered Insights</h4>
                    <p>Chat with your documents and get intelligent analysis</p>
                </div>
            </div>
            
            <div class="feature">
                <div class="feature-icon">🔒</div>
                <div class="feature-content">
                    <h4>Enterprise Security</h4>
                    <p>Advanced permissions and secure document sharing</p>
                </div>
            </div>
        </div>
        
        <div class="right-panel">
            <div class="form-container">
                <div class="nav-tabs">
                    <button class="nav-tab" onclick="showSignIn()">Sign In</button>
                    <button class="nav-tab active" onclick="showCreateOrg()">Create Org</button>
                    <button class="nav-tab" onclick="showJoinTeam()">Join Team</button>
                </div>
                
                <div id="create-org-form">
                    <h2 class="form-title">Create Organization</h2>
                    <p class="form-subtitle">Set up DocVault for your organization</p>
                    <form action="/register_org" method="post">
                        <div class="form-group">
                            <label class="form-label">Organization Name</label>
                            <input type="text" name="name" class="form-input" placeholder="Enter your organization name" required>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Your Full Name</label>
                            <input type="text" name="admin_name" class="form-input" placeholder="Enter your full name" required>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Email Address</label>
                            <input type="email" name="contact_email" class="form-input" placeholder="Enter your email" required>
                        </div>
                        <div class="form-group">
                            <label class="form-label">Password</label>
                            <input type="password" name="password" class="form-input" placeholder="Enter your password" required minlength="6">
                        </div>
                        <button type="submit" class="btn-primary">Create Organization →</button>
                    </form>
                </div>
            </div>
        </div>
        
        <script>
            function showSignIn() {{
                // Redirect to sign in page
                window.location.href = '/login';
            }}
            function showCreateOrg() {{
                // Already showing create org form
            }}
            function showJoinTeam() {{
                // Redirect to join team page
                window.location.href = '/join';
            }}
        </script>
    </body>
    </html>
    """

def join_team_template():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Join Team - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Join Your Team</h1>
            <p class="subtitle">Two ways to join your organization workspace</p>
            
            <div class="feature">
                <div class="feature-icon">🔗</div>
                <div class="feature-content">
                    <h4>Invite Link</h4>
                    <p>Use the invite link shared by your admin</p>
                </div>
            </div>
            
            <div class="feature">
                <div class="feature-icon">🏢</div>
                <div class="feature-content">
                    <h4>Organization ID</h4>
                    <p>Enter your organization ID directly</p>
                </div>
            </div>
        </div>
        
        <div class="right-panel">
            <div class="form-container">
                <div class="nav-tabs">
                    <button class="nav-tab" onclick="showSignIn()">Sign In</button>
                    <button class="nav-tab" onclick="showCreateOrg()">Create Org</button>
                    <button class="nav-tab active">Join Team</button>
                </div>
                
                <h2 class="form-title">Join Organization</h2>
                <p class="form-subtitle">Enter your organization ID to get started</p>
                
                <form action="/join_with_orgid" method="post">
                    <div class="form-group">
                        <label class="form-label">Organization ID</label>
                        <input type="text" name="org_id" class="form-input" placeholder="e.g., acme-1435" required>
                    </div>
                    <button type="submit" class="btn-primary">Continue with Org ID →</button>
                </form>
                
                <div class="text-center mt-4">
                    <p style="color: #6c757d; font-size: 14px;">
                        Have an invite link? <a href="/" style="color: #3498db;">Use invite link instead</a>
                    </p>
                </div>
            </div>
        </div>
        
        <script>
            function showSignIn() {{ window.location.href = '/login'; }}
            function showCreateOrg() {{ window.location.href = '/'; }}
        </script>
    </body>
    </html>
    """

def signup_form_template(org_id: str = "", org_name: str = ""):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Create Account - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Welcome to {org_name or 'Your Organization'}</h1>
            <p class="subtitle">Create your account to access the workspace</p>
            
            <div class="feature">
                <div class="feature-icon">🏢</div>
                <div class="feature-content">
                    <h4>Organization ID</h4>
                    <p>{org_id}</p>
                </div>
            </div>
            
            <div class="feature">
                <div class="feature-icon">🔒</div>
                <div class="feature-content">
                    <h4>Secure Access</h4>
                    <p>Your account will be linked to this organization</p>
                </div>
            </div>
        </div>
        
        <div class="right-panel">
            <div class="form-container">
                <h2 class="form-title">Create Your Account</h2>
                <p class="form-subtitle">Join your team workspace</p>
                
                <form action="/signup" method="post">
                    <div class="form-group">
                        <label class="form-label">Full Name</label>
                        <input type="text" name="full_name" class="form-input" placeholder="Enter your full name" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Email Address</label>
                        <input type="email" name="email" class="form-input" placeholder="Enter your email" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Password</label>
                        <input type="password" name="password" class="form-input" placeholder="Create a password" required minlength="6">
                    </div>
                    <div class="form-group">
                        <label class="form-label">Organization ID</label>
                        <input type="text" name="org_id" value="{org_id}" class="form-input" readonly style="background: #f8fafc; color: #6c757d;">
                    </div>
                    <button type="submit" class="btn-primary">Create Account →</button>
                </form>
                
                <div class="text-center mt-4">
                    <a href="/" class="btn-secondary">← Back to Home</a>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

def success_template(title: str, message: str, show_home_link: bool = True):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{title} - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Success!</h1>
            <p class="subtitle">{title}</p>
        </div>
        
        <div class="right-panel">
            <div class="form-container text-center">
                <div class="alert alert-success">
                    <h3>✅ {title}</h3>
                    <p>{message}</p>
                </div>
                {('<a href="/" class="btn-primary">Go to Home</a>' if show_home_link else '')}
            </div>
        </div>
    </body>
    </html>
    """

def error_template(title: str, message: str, show_home_link: bool = True):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{title} - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Error</h1>
            <p class="subtitle">Something went wrong</p>
        </div>
        
        <div class="right-panel">
            <div class="form-container text-center">
                <div class="alert alert-error">
                    <h3>❌ {title}</h3>
                    <p>{message}</p>
                </div>
                {('<a href="/" class="btn-primary">Go to Home</a>' if show_home_link else '')}
            </div>
        </div>
    </body>
    </html>
    """

def org_registered_template(org_id: str, org_name: str, invite_link: str):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Organization Created - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Organization Created!</h1>
            <p class="subtitle">Your workspace is ready</p>
            
            <div class="feature">
                <div class="feature-icon">🎉</div>
                <div class="feature-content">
                    <h4>Success!</h4>
                    <p>Your organization has been set up successfully</p>
                </div>
            </div>
        </div>
        
        <div class="right-panel">
            <div class="form-container">
                <div class="alert alert-success">
                    <h3>🎉 {org_name} Created Successfully!</h3>
                </div>
                
                <div class="invite-display">
                    <h4 style="margin-bottom: 12px; color: #2c3e50;">Share with Your Team</h4>
                    
                    <div style="margin-bottom: 16px;">
                        <label class="form-label">Organization ID</label>
                        <div class="org-id-display">{org_id}</div>
                        <p style="font-size: 12px; color: #6c757d;">Share this ID for direct registration</p>
                    </div>
                    
                    <div style="margin-bottom: 16px;">
                        <label class="form-label">Invite Link</label>
                        <div style="background: #f8fafc; padding: 8px; border-radius: 4px; word-break: break-all; font-size: 14px;">
                            <a href="{invite_link}" target="_blank" style="color: #3498db;">{invite_link}</a>
                        </div>
                        <p style="font-size: 12px; color: #6c757d;">Expires in 7 days</p>
                    </div>
                    
                    <div class="text-center">
                        <button onclick="copyInviteLink()" class="btn-primary" style="margin-right: 8px;">Copy Invite Link</button>
                        <button onclick="copyOrgId()" class="btn-secondary">Copy Org ID</button>
                    </div>
                </div>
                
                <div class="text-center mt-4">
                    <a href="/" class="btn-secondary">← Back to Home</a>
                </div>
            </div>
        </div>
        
        <script>
            function copyInviteLink() {{
                navigator.clipboard.writeText('{invite_link}').then(function() {{
                    alert('Invite link copied to clipboard!');
                }});
            }}
            function copyOrgId() {{
                navigator.clipboard.writeText('{org_id}').then(function() {{
                    alert('Organization ID copied to clipboard!');
                }});
            }}
        </script>
    </body>
    </html>
    """
