# IMPORTANT: GUIDANCE FOR THIS PROJECT

the notes below are notes for the entire project
for my project right now, i want to make an important tool for the below project

that tool will take inputs as general data
- messages
- emails
- past chats with language models
- reflections on learning
- work done while learning

and output .md files that find patterns in the input data and summarize those patterns, as well as just describe what is going on.

this should be done with a language model, `claude-sonnet-4-5-20250929` (i will provide api key)

# notes

ai twin
#ai
2025.10.5

focus on a core feature and value that will itself be good for easier to build
e.g. do a command and ai will write you context
context generation
insertion mechanics
how to be sure were right? (ig can have “wrong” buttons but that will be bad for ux


2025.10.3 considering the onboarding flowchart


Not as seamless as i hoped
Need for it to be like actually 30s

V2: decent



2025.10.3
talked to a guy:
uses llms instead of google nowadays
usually types a short message quickly, evaluates goodness
goodness = how affirmative the answer is
if its bad, then type up a longer answer (avoidance of typing more answers bc of time cost?)
kinda knows that longer questions will give better answers, although is also wary of context rotting
good questions:
how long are your messages to the llm’s usually?
if you type a longer message (or just in general), besides the question itself, what do you usually add along with the question?
how do you determine goodness of a response? (this one might be bad)
twinmind:
very passive, not really giving me anything
also stuff being locked behind time spent is annoying
2025.10.2
do work on the specific onboarding seamlessly context things
made flow chart and fleshed out some ideas
new name: refract ai / refract labs
(maybe dont call it “{thing} ai” bc too general
think abt other agent providers before using n8n
2025.10.1
context gap in product dev research report: https://notion.notion.site/notion/Future-of-Product-Development-Research-Report-26fefdeead0580b39a78cbcd1d921055
2025.9.28

genrally privacy is not the biggest concern; maybe think later on how to brand it in a way that is sufficient but thats all i really need 
the central question here is “how am i going to get that somewhat dubious info that is not being utilized right now?”
before that: “how do things like twinmind always have context, given that context windows are pretty small and scarce?”
uses RAG, very common approach, to implement understanding of person
crucial parts:
encoding
take knowledge and encode it into vectors
retrieval (getting the most similar knowledge text things)
take prompt, and find the most similar vectors, and then append the text corresponding to the most similar vectors to the prompt
this is not entirely clear to me right now but it seems that there are many tools made for this already. might want to play with this a bit first
so to beat them, things i want to have
more seamless entry
better and more accurate RAG
more modes of information gain
more modes of value instead of just chatbot + reminders
i also probably want to use twinmind for a bit to find its flaws
before 2025.9.28
https://atlassianblog.wpengine.com/wp-content/uploads/2025/09/atlassian-ai-collaboration-report-2025.pdf
“79% of information workers would use ai if it could access the right data and information”
evan: ai agent is really cool, privacy maybe not that big of concern
unique value: designing the systems to fill gaps of knowledge
cool to see it implemented in a non chatbot type feature
this can target ppl who dont usually use ai as well
a critical issue in much of llm use these days is a lack of context
tool that can combat that?
llm for prompting you in ways that make giving context fast and seamless
e.g. a platform or extension that has an llm backend that you give your prompt / what you want to do into and then it fleshes out your idea for you
good idea; building on, 
first have it connect to your everything that you have
read all your messages, see all your calendar and past calendar
possibly for this, also have it ask which stuff is good for looking at
continuously give you information about what it thinks about how you act and think, asks you how accurate it is, how it should refine it
provide scenarios you might be in, 
“ever wish you had a twin? now you do.”
so many applications: (a little bit weird and scary though)
writing stuff in your style
help you make decisions 
planning with you
ideating with you
talking with you
others can talk to “you” instead of you to save your time
it can seamlessly give you information about your own past life etc and give other models information about you (that you want it to give ofc) so that all models you interact with from then on will have really good context
crazy auto complete and other suggestions
personalized messages for reminders etc
uniqueness:
uses good strategies to fill its knowledge gaps and understand things about you normie assisntants dont
with this contextual power, not only can be more powerful in chatbot type applications, can do very powerful and seamless non chatbot things as well
research
generally people think its important
https://www.amazon.com/Personalized-Customer-Strategy-Age-AI/dp/1647826276/ref=as_li_tf_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0520271440&linkCode=as2&tag=teco06-20
book about personalization and ai
https://www.youtube.com/watch?v=vNCVrtwrAWg
ted talk: The Power of Personalization in the Age of AI | Mark Abraham | TED
https://www.ibm.com/think/topics/ai-personalization
https://openai.com/global-affairs/the-power-of-personalized-ai/?scrlybrkr=7aea1319
other same products:
https://twinmind.com/
very good, an app, nice logo, decent funcitonality
PROBABLY NOT AS DEEP AS I WOULD LIKE TO GO—seems like just some calendar syncing, previous notes undertanding, and memory recording
“imagine what it would be like to never forget anything”
https://www.delphi.ai/
save your knowledge for future, preserve yourself (NOT REALLY LIKE MY THING)
https://www.mindbank.ai/
tbh kinda like mine
https://monica.im/
just assistant
https://www.trymartin.com/pricing
just assistant
https://www.personal.ai/
kinda like assistant?
https://www.fieldy.ai/
ai note taker necklace, not like my thing
https://www.rewind.ai/

# advertizement i used (which has good info)

𝗣𝗿𝗼𝗯𝗹𝗲𝗺: AI tools always lack my personal context, so I painstakingly re-explain every time or get generic answers.

I’m exploring a lightweight solution that:
 — connects to the data you choose
 — targets knowledge gaps with questions
 — understands your objectives and where you are right now
 — slips that context into whatever tool you’re using

Looking for Bay Area collaborators :sparkles:
ML/RAG/app engineers, passionate people, ambitious builders.

Also early users who rely on AI daily and want sharper answers with less typing.
Interested? Comment or DM. Would love to jam :handshake:

#AI #productivity #context #RAG #BayArea :blush:

# a convo i had with someone about it:

[07:17]Anakin Skywalker Jr.: I'd love to hear more about why you think AI generics is a problem
[07:17]Anakin Skywalker Jr.: Saw your post on the Innovation Tech Hub page!
[17:41]astronomicalflower: because llm responses generally get much better as you give it more information about your goals and what you have currently
[17:42]astronomicalflower: a very simple example is telling it "build me an app" is much worse than something like "make an app that does x, y, and z and place a big emphasis on w because its really important to me, and the central ui theme we are going for is a"
[19:31]Anakin Skywalker Jr.: I mean now AI has memory - so it can always use default context to help you out

gpt is really really good at this - its able to figure out more about my interests as i had fed it into the memory - and everything we end up talking about in some way shape or form always has a way of going back to the memory - so gpt is actually able to pull certain pesronal memos
[19:31]Anakin Skywalker Jr.: But i do know what you mean
[20:10]astronomicalflower: yeah thats true, and a friend also told me this
[20:11]astronomicalflower: still, it feels like trusting the llm to implicitly learn something that is crucial to your use of its tools could be improved so much
[20:12]astronomicalflower: i want to make sure that the important pieces of context are emphasized, with specific instructions on what to do with that context and how to best apply it
[20:14]Anakin Skywalker Jr.: I like this alot for sure
[20:14]Anakin Skywalker Jr.: ahh now I see more abotu what you mean
[20:14]Anakin Skywalker Jr.: Thats actually really cool bro
[20:14]Anakin Skywalker Jr.: Def try experimenting around with all LLMs and see how far you can get with them
[20:14]Anakin Skywalker Jr.: Because now Im p sure chatgpt supports like app integration and whatnot so even though it may not be emphasized as much the potential of your work goes insane
[07:39]astronomicalflower: thank you
[07:39]astronomicalflower: yeah will defs play around with it, got a couple of cracked friends rn and were defs gonna build smth fun :)