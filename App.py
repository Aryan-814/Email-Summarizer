import os
from mobilerun import Mobilerun

os.environ["MOBILERUN_CLOUD_API_KEY"] = "<API KEY HERE>"

def main():
    
    client = Mobilerun(
        api_key=os.environ.get("MOBILERUN_CLOUD_API_KEY"), 
    )

    classification_task = """
    1. Open the Gmail app and identify the 5 most recent unread emails.
    2. For each unread mail do the following:
        1. Memorize the Subject and Sender for each.
        2. Open the email and Classify them into these categories:
        - 'Urgent' (Exams, Deadlines, Professors)
        - 'Career' (Internships, Jobs)
        - 'Admin' (University updates)
        - 'Other'
        3. Go to the home screen and open the 'Keep Notes' app (or default Notes app).
        4. Create a NEW note titled 'Student Inbox Summary' and properly wait for it to be saved and executed.
        5. In the note, type the email subjects grouped by their category. 
        Format it clearly like this:
        
        URGENT:
        - [Subject 1]
        - [Subject 2]
        
        CAREER:
        - [Subject 3]
        6. Wait for few seconds in the note section so that it can save it.
        7. Repeat for another email
    """

    print("--- Sending Task to MobileRun Cloud ---")
    
    try:
        response = client.tasks.run(
            llm_model="google/gemini-3-flash",
            task=classification_task,
            vision = True,
            device_id = "da699639-f314-4f51-8b27-0cdcfbed291d"
        )
        print("Task Finished!")
        print(f"Result ID: {response.id}")
        print("Full Response Data:")
        print(response)
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    print('STARTING THE PROCESS')
    main()
