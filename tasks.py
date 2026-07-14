from crewai import Task

class ResumeTasks:
    def generate_resume_task(self, agent, student_profile, job_description):
        return Task(
            description=f"Analyze the following student profile and job description.\\n\\nStudent Profile:\\n{student_profile}\\n\\nJob Description:\\n{job_description}\\n\\nCreate a highly tailored, ATS-friendly resume in Markdown format. Highlight the skills and projects from the profile that best align with the job description. Do not invent new skills or experience.",
            expected_output="A complete, ATS-friendly resume formatted in Markdown.",
            agent=agent,
            output_file="output/resume.md"
        )

    def evaluate_ats_task(self, agent, student_profile, job_description):
        return Task(
            description=f"Using the student profile, job description, and the recently generated resume context, evaluate the ATS compatibility. Provide a report that includes: 1) An ATS score out of 100, 2) Keyword analysis (matched vs missing), 3) Strengths, and 4) Weaknesses.\\n\\nStudent Profile:\\n{student_profile}\\n\\nJob Description:\\n{job_description}",
            expected_output="An ATS evaluation report in Markdown format containing the score, keyword analysis, strengths, and weaknesses.",
            agent=agent,
            output_file="output/ats_report.md"
        )

    def create_improvement_plan_task(self, agent, student_profile, job_description):
        return Task(
            description=f"Based on the student profile and the target job description, identify the gaps in the candidate's skill set.\\n\\nStudent Profile:\\n{student_profile}\\n\\nJob Description:\\n{job_description}\\n\\nProvide an improvement plan that includes: 1) Missing skills, 2) Recommended certifications or courses, 3) A short-term roadmap to become a highly competitive candidate for this role.",
            expected_output="A structured improvement plan in Markdown format.",
            agent=agent,
            output_file="output/improvement_plan.md"
        )
