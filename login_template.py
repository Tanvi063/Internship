from templates import get_docvault_style

def login_template():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sign In - DocVault</title>
        {get_docvault_style()}
    </head>
    <body>
        <div class="left-panel">
            <div class="logo">
                <div class="logo-icon">📄</div>
                <div class="logo-text">DocVault</div>
            </div>
            <h1 class="main-title">Welcome Back</h1>
            <p class="subtitle">Sign in to your organization workspace</p>
            
            <div class="feature">
                <div class="feature-icon">🏢</div>
                <div class="feature-content">
                    <h4>Organization Access</h4>
                    <p>Access your team's document workspace</p>
                </div>
            </div>
            
            <div class="feature">
                <div class="feature-icon">🔒</div>
                <div class="feature-content">
                    <h4>Secure Login</h4>
                    <p>Your credentials are protected and encrypted</p>
                </div>
            </div>
        </div>
        
        <div class="right-panel">
            <div class="form-container">
                <div class="nav-tabs">
                    <button class="nav-tab active">Sign In</button>
                    <button class="nav-tab" onclick="showCreateOrg()">Create Org</button>
                    <button class="nav-tab" onclick="showJoinTeam()">Join Team</button>
                </div>
                
                <h2 class="form-title">Welcome Back</h2>
                <p class="form-subtitle">Sign in to your organization workspace</p>
                
                <form action="/login" method="post">
                    <div class="form-group">
                        <label class="form-label">Organization ID</label>
                        <input type="text" name="org_id" class="form-input" placeholder="e.g., acme-1435" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Email Address</label>
                        <input type="email" name="email" class="form-input" placeholder="Enter your email" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Password</label>
                        <input type="password" name="password" class="form-input" placeholder="Enter your password" required>
                    </div>
                    <button type="submit" class="btn-primary">Sign In →</button>
                </form>
                
                <div class="text-center mt-4">
                    <p style="color: #6c757d; font-size: 14px;">
                        Don't have an account? <a href="/join" style="color: #3498db;">Join your team</a>
                    </p>
                </div>
            </div>
        </div>
        
        <script>
            function showCreateOrg() {{ window.location.href = '/'; }}
            function showJoinTeam() {{ window.location.href = '/join'; }}
        </script>
    </body>
    </html>
    """
