New `<host>/dev/futurecosts` endpoint which accepts a POST of 
```
{"run_uuid": <run_uuid of existing Scenario>}
```
which when the existing Scenario has an `optimal` status the POST to `dev/futurecosts` will create a `FutureCostsJob`. 

A `FutureCostsJob` creates 10 more `Scenario`s, one every 2 years into future (covering 20 years of future costs), with updated costs for Wind, PV, and Storage capital and O&M costs.

`run_uuid`s for the `futurecosts` scenarios can be obtained from `<host>/dev/futurecosts/<run_uuid of existing Scenario>/results`, which looks like:
```
{
    "description": "",
    "status": "optimal",
    "created": "2021-03-31T01:25:00.167Z",
    "base_scenario_id": "f3751bf2-304a-4b50-a792-226ef40b97d4",
    "base_year": 2021,
    "future_scenario1_id": "7c5df491-fc47-48fd-bc6f-8c723d220ca3",
    "future_year1": 2023,
    "future_scenario2_id": "a9f5aa25-4878-4825-9280-61815b4d98c2",
    "future_year2": 2025,
    "future_scenario3_id": "5e67c0e3-d554-4ea7-854a-29bf66bdc8b9",
    "future_year3": 2027,
    "future_scenario4_id": "f7b7cd4b-59fc-4443-ba12-1555396b99d2",
    "future_year4": 2029,
    "future_scenario5_id": "0d6aabac-b699-42e1-ab71-72f8ac83d0ea",
    "future_year5": 2031,
    "future_scenario6_id": "c72230f8-bdf9-4aaf-8a90-b33a387e2c35",
    "future_year6": 2033,
    "future_scenario7_id": "aa4e384b-f36c-4e3b-b530-5cd7733c9694",
    "future_year7": 2035,
    "future_scenario8_id": "253c874c-ec03-47f8-8d73-73c283cff108",
    "future_year8": 2037,
    "future_scenario9_id": "6e92508b-259c-4468-9157-6d361009be88",
    "future_year9": 2039,
    "future_scenario10_id": "0bc2187c-1c8a-415d-a5eb-55f67509ca75",
    "future_year10": 2041,
    "messages": [
        "GET the detailed results for each future_scenarioX_id at developer.nrel.gov/stable/job/<id>/results."
    ]
}
```
Note: the status above will be `Optimizing...` when at least one scenario is still running or if there is an error the status will be `At least one scenario has an error. Please check the individual results for more information.`.

