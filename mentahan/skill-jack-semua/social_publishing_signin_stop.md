# Social Publishing Sign In Stop Point

## Set the stop point before you sign in

- State the stop point in plain words before the first sign in attempt, such as two failed password attempts or one failed device approval or one verification code that does not arrive.

- Name the manual fallback before you start, such as posting from the phone app or saving a draft, so stopping still leaves a finished next step.

- Confirm the account and the verification destination the user expects before you send a code, and stop if the code goes to a different number or address.

- Check the connection state before you send a connect link again, and do not send the same link again after it opens the feed instead of a consent page.

## Stop the loop and switch to the fallback

- Stop the browser attempts in that session as soon as the stop point is reached, and report in one short line what failed and what the fallback is.

- Do not ask the user to repeat the same password or the same sign in step after two rejections in the same session.

- Look up the post or the schedule before any retry, because the first attempt may already have published, and keep each destination separate so a retry cannot duplicate a live post.

- If the user asks you to keep going after the stop point, agree to one more bounded attempt only, name its end in advance, and stop when it ends.

- Offer the manual phone step the user can finish in minutes, and ask the user to report back only if the app still asks for a password or the code still does not arrive.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing posts, reels and stories from a connected account.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for publishing text and media posts from a connected account.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Save the exact approved post as a draft before any sign in attempt, so a failed sign in never loses the post itself.

- Prefer the platform connector or its own scheduling over a browser sign in when the connector can publish the post.
