# Part B: DDQ Assistant

## The team
The Capital Partnerships team, who works with the LPs that invest in Insight's funds.

## The task
LPs (Limited Partners) are sending the Capital Partnerships team DDQ (Due Diligence questionnaire) forms to fill out, and they have to manually check, copy paste the data, and search for missing or new data.
I assume the Capital Partnerships team handles fundraising and LP relations, so they receive the DDQs.

## The solution
An agent that will search for the data, fill the DDQ and draft emails to stakeholders for missing data.

## Why did I choose this?
It's the team that brings in the funding for Insight's funds, so it's pivotal. It works directly with the LPs, and involves a lot of manual tasks that are relatively easy to automate.
It's high impact, relatively safe to automate and measurable.
It's also a process that can be reused by other teams that fill out forms by hand.
I assume each fundraise brings in many DDQs, each with hundreds of questions filled in by hand.

## How does the solution work
It's a Plugin package with an agent in its center that an employee triggers when they receive a DDQ to fill out.

1. The agent uses a Skill "Extract Questionnaire". It takes the file in any format and turns it into a clean list of questions, keeping the LP's own numbering.
2. The agent then uses a connector to go to Google Drive and Google Sheets and checks for the answers in the database and in past DDQs.
3. It then uses a skill "Match Answers" that will match the answers even if the wording is different.
4. The agent uses the skill "Data Freshness" to make sure the numbers have been recently updated. If they are not, they are marked as "Needs Update". I assume the database has the date each answer was last updated (Google Sheet cell change data, PDF date or otherwise).
5. The agent then uses the skill "Data Gaps" and drafts an email for each owner (for example: Legal, Finance etc.) with the missing questions.
6. The agent then uses the skill "Fill Questionnaire" to fill in the answers it has in a review sheet, and color codes them according to status (Approved, Updated needs approval and Waiting on Owner).
7. After the agent finishes filling in the DDQ, it sends it to a consistency checker agent that reviews it based on the database and past DDQs, and flags any differences.
8. When an owner sends an approved answer, the employee triggers the agent, and it uses the skill "Update Answer" to both update the DDQ and status, and update the database.
9. Once all the answers are in, the agent runs the consistency checker again. After the employee approves the review sheet, it uses the skill "Fill Questionnaire" to create a clean Google Doc with only the LP's questions and the approved answers, ready for the employee to send.

The agent does not send the DDQ itself, it only gives the finished DDQ for the employee to approve and send.

## Hooks
Since the agent has access to Gmail and sensitive data, the Plugin package includes Hooks to prevent:
1. Sending email
2. Filling data without a source
3. Updating the database without approval of the owner

That way it can't send email or fill an answer without a source, and every database update records who approved it and when.

## Introducing the solution to the team
At first, I would just introduce the part that extracts the questions, searches the database and retrieves the answers. We will run it in a Pilot alongside the manual process and compare them. We can then fix issues and improve.

Once the team trusts this part, we can add the part that reaches out to owners and retrieves the answers. As before, we will run it in a Pilot alongside the manual process, and iterate until the team approves.

Since the process never sends the final result alone, it will always need a human approval, and the team can decide on the depth and frequency they audit the agent's filled forms.

## Plugin contents
The main agent, a consistency checker agent, 6 Skills, 3 hooks.

The solution uses 3 connectors (Gmail, Drive, Sheets). I assume Insight uses Google Workspace and that IT already approved these connectors in Claude.

## How to measure
The goal is to take a 100% manual process and make it only 20% manual. That's my assumption of how much is left after the agent fills what it can. The real target is set from the baseline we take at the start of the pilot.

1. Compare time to fill a questionnaire before and after.
2. Count the number of answers taken automatically from the database.
3. While in Pilot, check the manual form vs the automatic form for inconsistencies.

## What's next
Use this as a template for other manual form filling tasks in the firm. Additionally, we can add an earlier step that checks the database even before a DDQ is sent, to flag missing important data.
