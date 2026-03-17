<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ student.name }} - UEI Portfolio</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    <style>
        .portfolio-header {
            text-align: center;
            padding: 3rem 1rem;
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(168, 85, 247, 0.2));
            border-radius: 1.5rem;
            margin-bottom: 2rem;
        }
        .verified-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: #22c55e;
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 2rem;
            font-size: 0.9rem;
            font-weight: 600;
        }
        .trust-score-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 1rem;
            border-radius: 2rem;
            font-size: 1rem;
            font-weight: 700;
            margin-top: 1rem;
        }
        .trust-high { background: rgba(34, 197, 94, 0.2); color: #22c55e; border: 2px solid #22c55e; }
        .trust-good { background: rgba(168, 85, 247, 0.2); color: #a855f7; border: 2px solid #a855f7; }
        .trust-moderate { background: rgba(251, 191, 36, 0.2); color: #fbbf24; border: 2px solid #fbbf24; }
        .trust-low { background: rgba(239, 68, 68, 0.2); color: #ef4444; border: 2px solid #ef4444; }
        .section-title {
            color: var(--secondary);
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid rgba(168, 85, 247, 0.3);
        }
        .verification-indicator {
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            background: #22c55e;
            color: white;
            padding: 0.15rem 0.4rem;
            border-radius: 0.3rem;
            font-size: 0.7rem;
            font-weight: 600;
        }
    </style>
</head>
<body>
    <nav>
        <div style="display: flex; align-items: center; gap: 10px;">
            <div class="uei-badge">UEI</div>
            <h2 style="font-weight: 800; letter-spacing: -1px;">Student Portfolio</h2>
        </div>
        <div>
            <span style="opacity: 0.7; font-size: 0.9rem;">Verified Education Record</span>
        </div>
    </nav>

    <div class="container">
        <div class="portfolio-header">
            {% if student.profile_pic %}
            <img src="{{ url_for('static', filename='uploads/profiles/' + student.profile_pic) }}" 
                 style="width: 120px; height: 120px; border-radius: 50%; object-fit: cover; border: 4px solid white; margin-bottom: 1.5rem;">
            {% endif %}
            <h1>{{ student.name }}</h1>
            <p style="opacity: 0.8; margin: 0.5rem 0; font-size: 1.1rem;">{{ student.uei_id }}</p>
            
            <div style="display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; margin-top: 1rem;">
                <div class="verified-badge">
                    ✓ Verified by UEI System
                </div>
                {% if trust_score is defined %}
                <div class="trust-score-badge 
                    {% if trust_score >= 80 %}trust-high
                    {% elif trust_score >= 60 %}trust-good
                    {% elif trust_score >= 40 %}trust-moderate
                    {% else %}trust-low{% endif %}">
                    Trust Score: {{ trust_score }}/100
                    {% if trust_score >= 80 %}★★★★★
                    {% elif trust_score >= 60 %}★★★★
                    {% elif trust_score >= 40 %}★★★
                    {% elif trust_score >= 20 %}★★
                    {% else %}★{% endif %}
                </div>
                {% endif %}
            </div>
        </div>

        <div class="grid">
            <!-- Academic Summary -->
            <div class="glass-card">
                <h3 class="section-title">Academic Summary</h3>
                <div style="background: rgba(99, 102, 241, 0.1); padding: 1.5rem; border-radius: 1rem; margin-bottom: 1rem;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h4 style="color: var(--primary); margin: 0;">10th Class</h4>
                        {% if student.class_10.is_verified %}
                        <span class="verification-indicator">✓ Verified</span>
                        {% endif %}
                    </div>
                    <p style="font-size: 2.5rem; font-weight: 800; color: var(--secondary); margin: 0.5rem 0;">{{ student.class_10.marks }}%</p>
                    <p style="opacity: 0.7;">{{ student.class_10.school_name }}</p>
                    <p style="font-size: 0.8rem; opacity: 0.5;">Year: {{ student.class_10.year }}</p>
                </div>
                
                {% if student.academic_history %}
                    <h4 style="margin-top: 1.5rem; color: var(--accent);">Higher Education</h4>
                    {% for record in student.academic_history %}
                    <div style="padding: 1rem; background: rgba(255,255,255,0.05); border-radius: 0.5rem; margin-top: 0.5rem;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong>{{ record.course }}</strong>
                            {% if record.is_verified %}
                            <span class="verification-indicator">✓ Verified</span>
                            {% endif %}
                        </div>
                        <p style="opacity: 0.8; margin-top: 0.5rem;">{{ record.institution }}</p>
                        <p>Marks: {{ record.marks }} | Year: {{ record.year }}</p>
                    </div>
                    {% endfor %}
                {% endif %}
            </div>

            <!-- Achievements -->
            <div class="glass-card">
                <h3 class="section-title">Achievements</h3>
                {% if student.achievements %}
                    {% for item in student.achievements %}
                    <div style="border-left: 3px solid var(--accent); padding-left: 1rem; margin-bottom: 1.5rem;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong style="font-size: 1.1rem;">{{ item.title }}</strong>
                            {% if item.is_verified %}
                            <span class="verification-indicator">✓</span>
                            {% endif %}
                        </div>
                        {% if item.category %}
                        <span style="background: var(--accent); padding: 0.2rem 0.5rem; border-radius: 0.3rem; font-size: 0.7rem; margin-top: 0.5rem; display: inline-block;">
                            {{ item.category }}
                        </span>
                        {% endif %}
                        <p style="opacity: 0.8; margin-top: 0.5rem;">{{ item.description }}</p>
                        <small style="opacity: 0.5;">{{ item.date }}</small>
                    </div>
                    {% endfor %}
                {% else %}
                    <p style="opacity: 0.6; text-align: center; padding: 2rem;">No achievements recorded yet.</p>
                {% endif %}
            </div>

            <!-- Activities -->
            <div class="glass-card">
                <h3 class="section-title">Activities</h3>
                {% if student.activities %}
                    {% for item in student.activities %}
                    <div style="border-left: 3px solid var(--primary); padding-left: 1rem; margin-bottom: 1.5rem;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong style="font-size: 1.1rem;">{{ item.title }}</strong>
                            {% if item.is_verified %}
                            <span class="verification-indicator">✓</span>
                            {% endif %}
                        </div>
                        {% if item.category %}
                        <span style="background: var(--primary); padding: 0.2rem 0.5rem; border-radius: 0.3rem; font-size: 0.7rem; margin-top: 0.5rem; display: inline-block;">
                            {{ item.category }}
                        </span>
                        {% endif %}
                        <p style="opacity: 0.8; margin-top: 0.5rem;">{{ item.description }}</p>
                        <small style="opacity: 0.5;">{{ item.date }}</small>
                    </div>
                    {% endfor %}
                {% else %}
                    <p style="opacity: 0.6; text-align: center; padding: 2rem;">No activities recorded yet.</p>
                {% endif %}
            </div>

            <!-- Stats -->
            <div class="glass-card" style="text-align: center;">
                <h3 class="section-title">Portfolio Stats</h3>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1.5rem;">
                    <div style="background: rgba(99, 102, 241, 0.1); padding: 1rem; border-radius: 0.75rem;">
                        <h2 style="color: var(--primary);">{{ student.achievements | length }}</h2>
                        <p style="font-size: 0.9rem;">Achievements</p>
                    </div>
                    <div style="background: rgba(168, 85, 247, 0.1); padding: 1rem; border-radius: 0.75rem;">
                        <h2 style="color: var(--secondary);">{{ student.activities | length }}</h2>
                        <p style="font-size: 0.9rem;">Activities</p>
                    </div>
                    <div style="background: rgba(236, 72, 153, 0.1); padding: 1rem; border-radius: 0.75rem;">
                        <h2 style="color: var(--accent);">{{ student.certificates | length }}</h2>
                        <p style="font-size: 0.9rem;">Certificates</p>
                    </div>
                    <div style="background: rgba(34, 197, 94, 0.1); padding: 1rem; border-radius: 0.75rem;">
                        <h2 style="color: #22c55e;">{{ student.academic_history | length + 1 }}</h2>
                        <p style="font-size: 0.9rem;">Education Records</p>
                    </div>
                </div>
                
                {% if trust_score is defined %}
                <hr style="margin: 2rem 0; opacity: 0.1;">
                <div>
                    <h4 style="opacity: 0.8; margin-bottom: 1rem;">Trust Score Breakdown</h4>
                    <div style="background: rgba(255,255,255,0.05); padding: 1rem; border-radius: 0.75rem;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                            <span>10th Class Verified</span>
                            <span style="color: #22c55e;">+20</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                            <span>Higher Education Verified</span>
                            <span style="color: {% if student.academic_history | selectattr('is_verified') | list | length > 0 %}#22c55e{% else %}#ef4444{% endif %};"
                                >+{{ [student.academic_history | selectattr('is_verified') | list | length * 10, 30] | min }}</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                            <span>Documents Verified</span>
                            <span style="color: {% if student.certificates | selectattr('verification_status', 'equalto', 'verified') | list | length > 0 %}#22c55e{% else %}#ef4444{% endif %};"
                                >+{{ [student.certificates | selectattr('verification_status', 'equalto', 'verified') | list | length * 5, 20] | min }}</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 0.5rem; margin-top: 0.5rem;">
                            <span><strong>Total Score</strong></span>
                            <span style="font-size: 1.5rem; font-weight: 800; color: {% if trust_score >= 80 %}#22c55e{% elif trust_score >= 60 %}#a855f7{% elif trust_score >= 40 %}#fbbf24{% else %}#ef4444{% endif %};">
                                {{ trust_score }}
                            </span>
                        </div>
                    </div>
                </div>
                {% endif %}
            </div>
        </div>

        <footer style="text-align: center; padding: 3rem 1rem; opacity: 0.5; font-size: 0.85rem;">
            <p>© 2024 Unified Education Interface (UEI)</p>
            <p style="margin-top: 0.5rem;">This portfolio is verified and maintained by UEI system.</p>
            <p style="margin-top: 0.5rem;">Verify authenticity: <code>{{ request.url_root }}api/student/{{ student.uei_id }}</code></p>
        </footer>
    </div>
</body>
</html>
