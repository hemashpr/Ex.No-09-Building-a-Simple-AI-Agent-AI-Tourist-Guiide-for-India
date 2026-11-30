# Experiment 9: Building a Simple AI Agent - AI Tourist Guide for India

**Course:** Artificial Intelligence and Applications  
**Experiment:** Goal-based AI agent using Python

## Aim

To design, implement and test a simple goal-based AI agent in Python that plans a personalised India trip itinerary for a tourist, based on the tourist's interest, trip duration and daily budget.

## Introduction

An AI agent perceives its environment and acts upon it to achieve a goal. The PEAS framework describes an agent through its **Performance measure, Environment, Actuators and Sensors**. Common agent types include simple reflex agents, goal-based agents and utility-based agents.

In this experiment, the tourist's preferences form the goal. The agent reads the profile, reasons over a knowledge base of Indian destinations, prepares a day-wise itinerary and presents the recommendation.

## Procedure

### Step 1: Import the required library

The program imports Python's `textwrap` module. It is used to wrap long destination descriptions so that the itinerary is easier to read in the console.

```python
import textwrap
```

### Step 2: Define the agent's knowledge base

The environment knowledge is stored as a list of dictionaries, with one dictionary for each destination. Each record contains the destination name, state, category, estimated cost per day, best season and a short description. The agent uses this information to select suitable destinations.

The complete destination database is included in the source code file: [tourist_agent.py](tourist_agent.py).

A representative record is shown below:

```python
{
    "name": "Taj Mahal, Agra",
    "state": "Uttar Pradesh",
    "category": "heritage",
    "cost_per_day": 2500,
    "season": "Oct-Apr",
    "description": "The iconic white-marble mausoleum and a UNESCO World Heritage Site."
}
```

### Step 3: Perceive - read the tourist's goal and preferences

The `perceive()` function represents the agent's sensors. It reads the tourist's interest category, trip duration and daily budget, validates the numerical inputs and displays the profile that the agent has understood.

```python
def perceive(profile):
    interest = profile["interest"].strip().lower()
    days = int(profile["days"])
    budget = int(profile["daily_budget"])

    if days < 1 or budget < 1:
        raise ValueError("Trip days and daily budget must be positive.")

    print("PERCEPTION")
    print(f"Interest     : {interest}")
    print(f"Trip duration: {days} days")
    print(f"Daily budget : Rs. {budget:,}")

    return {
        "interest": interest,
        "days": days,
        "daily_budget": budget
    }
```

### Step 4: Reason - filter and rank matching destinations

The `reason()` function compares each destination with the tourist's requested category and daily budget. It first selects destinations in the requested category that fit the budget and sorts them by cost. If no destination in that category fits the budget, it uses the category matches sorted from lowest to highest cost.

```python
def reason(goal):
    category_matches = [
        place for place in destinations
        if place["category"] == goal["interest"]
    ]

    affordable = [
        place for place in category_matches
        if place["cost_per_day"] <= goal["daily_budget"]
    ]

    if affordable:
        selected = sorted(
            affordable,
            key=lambda place: place["cost_per_day"]
        )
        print("REASONING")
        print(
            f"Found {len(selected)} {goal['interest']} "
            "destination(s) within budget."
        )
    elif category_matches:
        selected = sorted(
            category_matches,
            key=lambda place: place["cost_per_day"]
        )
        print("REASONING")
        print("No exact-budget match. Showing destinations "
              "in this category from lowest cost.")
    else:
        raise ValueError(
            f"No destinations are listed for category: "
            f"{goal['interest']}"
        )

    return selected
```

### Step 5: Plan - build a day-wise itinerary

The `plan()` function allocates up to three consecutive days to each selected destination. It moves to the next destination when the allocated days are used and cycles through the selected destinations when the requested trip is longer. It also calculates the estimated cost for each itinerary block.

```python
def plan(goal, selected):
    remaining = goal["days"]
    itinerary = []
    index = 0

    while remaining > 0:
        place = selected[index % len(selected)]
        allocated_days = min(3, remaining)

        itinerary.append({
            "destination": place,
            "days": allocated_days,
            "cost": allocated_days * place["cost_per_day"]
        })

        remaining -= allocated_days
        index += 1

    return itinerary
```

### Step 6: Act - present the recommendation

The `act()` function represents the agent's actuator. It prints the day-wise itinerary, destination, category, best season, estimated daily cost, description and total estimated trip cost.

```python
def act(goal, itinerary):
    print("\nRECOMMENDED INDIA ITINERARY")
    print("=" * 64)

    day_number = 1
    total_cost = 0

    for stop in itinerary:
        place = stop["destination"]
        first_day = day_number
        last_day = day_number + stop["days"] - 1

        print(
            f"Days {first_day}-{last_day}: "
            f"{place['name']} ({place['state']})"
        )
        print(f"Category : {place['category'].replace('_', ' ').title()}")
        print(f"Season   : {place['season']}")
        print(f"Estimate : Rs. {place['cost_per_day']:,} per day")
        print(textwrap.fill(place["description"], width=64))
        print(f"Block cost: Rs. {stop['cost']:,}\n")

        total_cost += stop["cost"]
        day_number = last_day + 1

    print("-" * 64)
    print(f"Trip duration       : {goal['days']} days")
    print(f"Estimated total cost: Rs. {total_cost:,}")
    print(
        "Note: Estimates are illustrative and exclude "
        "inter-city travel unless stated."
    )
```

### Step 7: Run the agent loop

The `run_agent()` function connects the four stages in sequence: Perceive, Reason, Plan and Act. It forms the complete goal-based agent cycle.

```python
def run_agent(profile):
    goal = perceive(profile)
    selected = reason(goal)
    itinerary = plan(goal, selected)
    act(goal, itinerary)
```

### Step 8: Test the agent with sample tourist profiles

Three sample profiles are used to test the agent with different interests, durations and budgets: a budget heritage traveller, an adventure seeker and a family planning a beach holiday.

```python
sample_profiles = [
    {
        "name": "Ananya - Budget Heritage Traveller",
        "interest": "heritage",
        "days": 6,
        "daily_budget": 3000
    },
    {
        "name": "Rohan - Adventure Seeker",
        "interest": "adventure",
        "days": 5,
        "daily_budget": 5000
    },
    {
        "name": "Family - Beach Holiday",
        "interest": "beach",
        "days": 7,
        "daily_budget": 6000
    }
]

if __name__ == "__main__":
    for profile in sample_profiles:
        print("\n" + "#" * 64)
        print(profile["name"].upper())
        print("#" * 64)
        run_agent(profile)
```

## Complete Source Code

The full, runnable Python program, including the destination knowledge base and all functions, is provided here:

[**tourist_agent.py - Complete source code**](tourist_agent.py)

Run the program using:

```bash
python tourist_agent.py
```

## Output

The program was executed with all three sample tourist profiles. The resulting console output is shown below.

### Session 1: Budget Heritage Traveller

The agent perceives a six-day heritage trip with a daily budget of Rs. 3,000. It finds three heritage destinations within budget and selects Hampi and the Taj Mahal in ascending cost order for the six-day itinerary.

```text
PROFILE 1: ANANYA - BUDGET HERITAGE TRAVELLER
PERCEPTION
Interest     : heritage
Trip duration: 6 days
Daily budget : Rs. 3,000

REASONING
Found 3 heritage destination(s) within budget.

RECOMMENDED INDIA ITINERARY
Days 1-3: Hampi (Karnataka)
Category : Heritage
Season   : Nov-Feb
Estimate : Rs. 2,200 per day
Block cost: Rs. 6,600

Days 4-6: Taj Mahal, Agra (Uttar Pradesh)
Category : Heritage
Season   : Oct-Apr
Estimate : Rs. 2,500 per day
Block cost: Rs. 7,500

Trip duration       : 6 days
Estimated total cost: Rs. 14,100
```

### Session 2: Adventure Seeker

The agent perceives a five-day adventure trip with a daily budget of Rs. 5,000. It selects Coorg and Spiti Valley and allocates three days to Coorg and two days to Spiti Valley.

```text
PROFILE 2: ROHAN - ADVENTURE SEEKER
PERCEPTION
Interest     : adventure
Trip duration: 5 days
Daily budget : Rs. 5,000

REASONING
Found 2 adventure destination(s) within budget.

RECOMMENDED INDIA ITINERARY
Days 1-3: Coorg (Karnataka)
Category : Adventure
Season   : Oct-Mar
Estimate : Rs. 4,000 per day
Block cost: Rs. 12,000

Days 4-5: Spiti Valley (Himachal Pradesh)
Category : Adventure
Season   : May-Oct
Estimate : Rs. 5,000 per day
Block cost: Rs. 10,000

Trip duration       : 5 days
Estimated total cost: Rs. 22,000
```

### Session 3: Family Beach Holiday

The agent perceives a seven-day beach trip with a daily budget of Rs. 6,000. It selects Goa and the Andaman Islands and cycles back to Goa for the remaining seventh day.

```text
PROFILE 3: FAMILY - BEACH HOLIDAY
PERCEPTION
Interest     : beach
Trip duration: 7 days
Daily budget : Rs. 6,000

REASONING
Found 2 beach destination(s) within budget.

RECOMMENDED INDIA ITINERARY
Days 1-3: Goa Beaches (Goa)
Category : Beach
Season   : Nov-Feb
Estimate : Rs. 3,500 per day
Block cost: Rs. 10,500

Days 4-6: Andaman Islands (Andaman and Nicobar Islands)
Category : Beach
Season   : Nov-Apr
Estimate : Rs. 5,500 per day
Block cost: Rs. 16,500

Days 7-7: Goa Beaches (Goa)
Category : Beach
Season   : Nov-Feb
Estimate : Rs. 3,500 per day
Block cost: Rs. 3,500

Trip duration       : 7 days
Estimated total cost: Rs. 30,500
```

### Combined Console Output

![Console output showing the three sample tourist profiles and generated itineraries](images/tourist-agent-output.svg)

The complete output is also available in [sample_output.txt](sample_output.txt).

## Conclusion

Thus, a simple goal-based AI Tourist Agent for India was designed, implemented and tested using Python. The agent follows the Perceive → Reason → Plan → Act cycle: it perceives a tourist's goal (interest, duration and budget), reasons over a knowledge base of Indian destinations to find matching options, plans a day-wise itinerary, and acts by presenting a trip recommendation with estimated costs. The experiment demonstrates the core building blocks of autonomous agents: environment knowledge, perception, reasoning, planning and action.

**Note:** Destination costs and seasonal recommendations are illustrative values stored in the program's knowledge base. They are not live quotes or verified travel prices. The itinerary does not calculate travel time, route distance or inter-city transportation costs.
