# Fallback intake question prompt

Use this format only when the structured `question` tool is unavailable, such as inside a restricted subagent. Keep the number of questions small and wait for the user's reply.

Before I start, I need a few decisions. Reply with something like `1A, 2B, 3: your own answer`.

1. **<Question about deliverable or goal>**
   - **A. <Recommended option>** — <one-line reason>
   - **B. <Alternative>** — <when to choose it>
   - **C. <Alternative>** — <when to choose it>
   - Or type your own answer.

2. **<Question about scope or files>**
   - **A. <Recommended scope>**
   - **B. <Broader scope>**
   - **C. <Narrower scope>**

3. **<Question about permission/risk>**
   - **A. <Read-only / plan first>**
   - **B. <Local edits and tests allowed>**
   - **C. <Installs/network/external actions allowed with confirmation>**

4. **<Question about depth/verification>**
   - **A. <Fast useful result>**
   - **B. <Standard implementation with checks>**
   - **C. <Thorough implementation with tests and evidence>**

If you say “you choose”, I will use the recommended options above, state the assumptions, and still ask before destructive, paid, public, credentialed, or hard-to-reverse actions.
