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

None yet. This section will show the share of test conversations passed, by language, including the ones that fail.

## Run it

```
pip install -r requirements.txt
pytest
python chat.py
```

## How it was made

The tests and file layout were drafted with Claude. I write the code in `arin/` myself.

Mayur Jondhale, MSc Artificial Intelligence, Aston University
