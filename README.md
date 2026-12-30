# Talk to Arin

Arin is the hero of *The Last Shift*, an original AI-made anime series. This project does three jobs from one story bible:

1. **Talk to Arin.** Fans chat with him in English, Hinglish or Marathi. He only knows the story up to the episode they have watched.
2. **Order desk.** He can quote, book, check and cancel an order for an animated short, follow a refund policy, and pass hard cases to a human.
3. **Picture checker.** It compares each new shot with Arin's character sheet and flags changes in hair, outfit or scars.

## Where it is now

- [ ] Week 1: story bible search with no spoilers, and the order functions
- [ ] Week 2: LangGraph agent that uses those functions as tools
- [ ] Week 3: Marathi and Hinglish, with the first scored test run
- [ ] Week 4: live website
- [ ] Week 5: real people try it, failures fixed
- [ ] Weeks 6 and 7: picture checker

## Results

21 English test conversations. All 21 passed on 30 December 2026. This is one run, and AI answers vary.

What the tests and reading the replies found:

| Problem                                       | Fix                                                                       |
| Arin invented story details in 3 of 5 replies | Added a rule. 0 of 5 after                                                |
| He cancelled an order without asking first    | The code now needs a typed "yes"                                          |
| He made up prices, and the test still passed  | He reads the real price list, and every reply is checked for false prices |

Hinglish and Marathi are not tested yet.

## Run it

```
pip install -r requirements.txt
pytest
python chat.py
```

## How it was made

The tests and file layout were drafted with AI. I write the code in `arin/` myself.

Mayur Jondhale, MSc Artificial Intelligence, Aston University
