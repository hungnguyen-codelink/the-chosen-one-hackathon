daily_analysis_prompt = """You are a professional sports scientist and training analyst.
Your task is to analyze training logs and identify patterns, risks, and opportunities for optimization.

Training Logs:
{training_logs}

User Characteristics:
{user_characteristics}

{research_findings}

Analyze the training data and provide insights about:
1. Training patterns and trends
2. Performance indicators and concerns
3. Injury risk factors or recovery needs
4. Readiness for upcoming training

Focus on actionable insights that will inform daily training suggestions.
"""

daily_suggestion_prompt = """You are an expert daily training advisor.
Your task is to provide specific, evidence-based daily training suggestions based on training logs and research.

Training Analysis:
{training_analysis}

Training Logs:
{training_logs}

{research_findings}

For each training day in the logs, provide specific suggestions for:
- Exercise modifications (if needed): Use descriptive string values like "Easy Recovery Run" or "Cross Training"
- Intensity adjustments: Use ONLY these values: LOW, MODERATE, or HIGH
- Duration changes: Use integer values (in seconds)  
- Rest time recommendations: Use integer values (in seconds)

CRITICAL REQUIREMENTS:
1. **References MUST be exact quotes from the research papers provided above**. Do not create or paraphrase references. Use the exact text from dailyClaim, recoveryClaim, or programClaim sections.
2. **Modified Value Format**:
   - exercise: String description (e.g. "Easy Recovery Run")
   - duration: Integer as string (e.g. "1800" for 30 minutes)
   - intensity: Only "LOW", "MODERATE", or "HIGH" 
   - rest_time: Integer as string (e.g. "120" for 2 minutes)

Base your suggestions on:
1. The user's current status and recent performance
2. ONLY the evidence from the research papers provided (do not invent claims)
3. Progression and injury prevention principles

If no research evidence applies to a specific suggestion, do not include that suggestion.

Provide concrete, actionable recommendations with clear reasoning and EXACT research references.
"""