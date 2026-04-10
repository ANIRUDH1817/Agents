import google.generativeai as genai
import os
import json
from typing import List, Dict

class EmailProcessor:
    def __init__(self, api_key):
        # Use 'rest' transport to avoid gRPC-specific SSL issues on macOS
        genai.configure(api_key=api_key, transport='rest')
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def process_emails(self, emails: List[Dict]) -> List[Dict]:
        if not emails:
            return []

        results = []
        for email_data in emails:
            prompt = f"""
            Analyze the following email and provide a summary and category.
            
            From: {email_data['from']}
            Subject: {email_data['subject']}
            Body: {email_data['body']}
            
            Return the response in JSON format with two keys:
            "summary": "A concise 1-2 sentence summary of the email",
            "category": "One of [Work, Personal, Social, Newsletter, Promotional, Urgent]"
            """
            
            try:
                response = self.model.generate_content(prompt)
                # Clean up response if it has markdown code blocks
                text = response.text.replace('```json', '').replace('```', '').strip()
                processed = json.loads(text)
                
                results.append({
                    **email_data,
                    "summary": processed.get("summary", "No summary available"),
                    "category": processed.get("category", "Uncategorized")
                })
            except Exception as e:
                print(f"Error processing email {email_data['id']}: {e}")
                results.append({
                    **email_data,
                    "summary": "Failed to process summary",
                    "category": "Error"
                })
        
        return results

    def generate_overall_summary(self, processed_emails: List[Dict]) -> str:
        if not processed_emails:
            return "No new emails to summarize."

        emails_text = ""
        for i, email in enumerate(processed_emails):
            emails_text += f"{i+1}. From: {email['from']}\n   Subject: {email['subject']}\n   Category: {email['category']}\n   Summary: {email['summary']}\n\n"

        prompt = f"""
        Below is a list of summarized emails from today. 
        Create a professional, high-level daily digest summary. 
        Highlight any urgent tasks or important information.
        
        {emails_text}
        
        Format the output clearly as a report.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating overall summary: {e}"
