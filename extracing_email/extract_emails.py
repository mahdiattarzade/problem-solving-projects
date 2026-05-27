import re
from collections import defaultdict


def extract_text(text:str)->defaultdict[str,list[str]]:

    """
    Extracts all unique email addresses from the given text,
    groups them by domain, and returns a defaultdict where:

        key: domain name (e.g., 'gmail.com')
        value: list of email addresses under that domain

    Parameters:
        text (str): The input text containing email addresses.

    Returns:
        DefaultDict[str, List[str]]: A mapping of domain to list of unique emails.
    """
    emails=re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z]+\.[a-zA-Z]{2,}",text)
    emails:set[str]=set(emails)
    email_groups=defaultdict(list)
    print(emails)
    for email in emails:
        user,domain=email.split('@')
        email_groups[domain].append(email)

    sorted_emails=sorted(email_groups.items(),key=lambda item:len(item[1]),reverse=True )
    return sorted_emails
       

text = """
    Contact us at info@gmail.com or sales@yahoo.com.
    You can also reach out to support@outlook.com or hello@gmail.com.
    For job applications, email hr@company.com or work@company.com.
    info@gmail.com, hello@gmail.com, hr@company.com
"""
extracted_text=extract_text(text)
for domain,email in extracted_text:
       print(f"{domain}: {len(email)} -> {email}")
# or 

import re
from collections import defaultdict
from typing import List, DefaultDict

class EmailExtractor:
    def __init__(self, text: str):
        """
        Initialize the extractor with input text.
        """
        self.text = text
        self.emails: set[str] = set()
        self.email_groups: DefaultDict[str, List[str]] = defaultdict(list)

    def extract_emails(self) -> None:
        """
        Extract all unique email addresses from the text and store them in self.emails.
        """
        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z]+\.[a-zA-Z]{2,}"
        found_emails = re.findall(pattern, self.text)
        self.emails = set(found_emails)

    def group_by_domain(self) -> None:
        """
        Group the extracted emails by domain and store in self.email_groups.
        """
        for email in self.emails:
            _, domain = email.split("@")
            self.email_groups[domain].append(email)

    def get_grouped_emails(self) -> DefaultDict[str, List[str]]:
        """
        Return the grouped emails.
        """
        return self.email_groups

    def print_summary(self) -> None:
        """
        Print the email groups sorted by number of emails.
        """
        sorted_domains = sorted(self.email_groups.items(), key=lambda item: len(item[1]), reverse=True)
        for domain, emails in sorted_domains:
            print(f"{domain}: {len(emails)} → {emails}")

    def process(self) -> None:
        """
        Perform the full process: extract, group, and print.
        """
        self.extract_emails()
        self.group_by_domain()
        self.print_summary()
