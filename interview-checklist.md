# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

MODULE 1
1. there are, clients, server, gemini for ai chat, and langsmith to see how many tokens are used for a conversation
2.
3.
4. we try 3 times, after which we say an error occured try again in some time
5.
6.
7. it costs 75 tokens with 1.1 sec of delay
8. we made a AI chat bot which answers finance related Qs


MODULE 2

1.

2. we cross check the citations in the AI's answer

3.

4.

5.

6. top k elements in a priority queue

7.

8. we built a RAG system for a policy book


MODULE 3A
1. we have made a mcp, we can query the tools and call a tool, in the tool the context is fed by the system not by the ai agent.
2. 
3. the agent is not allowed to pass the client id, the system is used, so there is no mishap
4.
5. only the text from client is sent, the agent the calls the function without any parameters
6. 
7.
8. we made a mcp server, for now, the chat bot is not connected

MODULE 3B
1. Guard blocks unauthorized access; agent coordinates AI and tools through LangGraph nodes and routing.
2. 
3. Cannot access others' data (regex guard) or exceed four calls (routing edge check).
4.
5. 
6. Conversation list flows through nodes, maintaining context while injecting tool results for AI.
7.
8. Guard and agent with code-enforced limits. Followed G.U.I.D.E.: requirements, plan, implement, test.

MODULE 4

1. 

2. 

3. No AI, files, database, or clock inside decide_claim(). Pure function signature enforces it.

4.

5. 

6. Set of (vendor, date) tuples. O(1) duplicate lookup instead of O(n) iteration through claims.

7. Zero cost, instant. No AI call—pure Python decision logic runs in milliseconds locally

8. Built decide_claim() with three financial rules. Followed G.U.I.D.E.: requirements, plans, code, tests, commit.


MODULE 5

1. 

2. 

3. The agent can't forge links or decide twice; HMAC signatures and guarded UPDATEs enforce this.

4. 

5. 

6. HMAC-SHA256 for unforgeable signatures; single guarded UPDATE for race-safe "first click wins" logic.

7. 

8. Four cryptographic link functions using HMAC; followed G.U.I.D.E. workflow with student approvals at each stage.

MODULE 6

1. Handler routes requests. Agent reasons with tools (search, claims). Receipt reader extracts data. Separate concerns, testable parts.

2.  Evals test expectations (cites rules, refuses mistakes). Hallucination rate tracks invented rules. Manual checks verify security guardrails.

3. 

4. 

5. 

6. 

7. $0.0090 for 14 cases, median 3.73 seconds per case. Free tier actual cost: zero rupees.

8. Added two eval cases to scenarios.yaml. Followed G.U.I.D.E.: requirements, plan, code, test, commit with audit trail.