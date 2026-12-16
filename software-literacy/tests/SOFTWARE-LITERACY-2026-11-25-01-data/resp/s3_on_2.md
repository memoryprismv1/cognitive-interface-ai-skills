You don't have to read the code to check this. The real test is the one you care about: does a message typed into the form end up in your inbox?

**Why "all tests pass" doesn't settle it**

A **test** is a small automated check that one specific thing behaves as expected. "All tests pass" only means the checks it ran gave the results it expected. It doesn't say which checks those were or what they left out. Two things in particular:

- **Tests often don't send real email.** Developers usually swap in a fake mail service during tests (this is called a **mock**). That way tests run fast and nobody's inbox fills up. So a passing test can mean "the form *tried* to hand off an email" and still not mean "an email arrived."
- **The tests may have been written in the same session as the fix.** If the AI misunderstood the problem, its tests can share the same misunderstanding and still pass.

So the AI's claim might well be true. It just isn't proof that email arrives.

**Check it yourself (about 5 minutes)**

1. **Find out where the fix lives.** Ask the AI: "Is this change on my live website, or only on the copy running on your side?" A fix that hasn't been **deployed** (pushed to the live site) won't change anything your visitors see.
2. **Use the form on the live site, the way a visitor would.** Fill it in with something easy to spot, like "Test 1 – 3:15pm".
3. **Check the inbox the emails should go to.** Look in spam/junk too. Give it a few minutes.
4. **Try it once more with different details.** Use a different sender email address, and a longer message if you like. One success shows it *can* work. Two or three give you more confidence that it works reliably.
5. **Watch what the form shows after you press send.** A "Thanks, we got your message" screen only means the website accepted the form. It doesn't prove an email went out. Only the inbox tells you that.

If the email arrives, that's real evidence it's fixed. If it doesn't, you've learned something useful and specific to report back.

**Questions worth asking the AI**

You can paste these straight in:

- "What was the bug, in plain language, and what did you change?"
- "Which tests did you run, and did any of them send a real email, or was email faked?"
- "What hasn't been tested?"
- "Does sending email depend on any settings or passwords on the live site (for example an email-service key)? Are those set up there?"

That last one matters. A common reason contact forms work in testing but fail on the live site is that the live site is missing the login details for the email service. Those details are often called **secrets** or **environment settings**. They're stored separately from the code, so a code fix alone won't help if they're missing.

**If it still doesn't work**

Tell the AI exactly what you saw: "I submitted the form on the live site at 3:15pm, got the thank-you page, but no email arrived, not in spam either." Concrete details like that help it more than "still broken." You can also ask it to check the **logs**, the record the server keeps of what happened. They often show whether the email was attempted and why it failed.

[Software Literacy used]
