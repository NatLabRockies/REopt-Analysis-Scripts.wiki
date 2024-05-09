![image](https://github.com/NREL/REopt-API-Analysis/assets/16725585/a1fa4572-4b40-49ba-b2f1-563e5ce16570)

## Welcome to the REopt-Analysis-Scripts wiki!
The REopt® model recommends an optimal mix of renewable energy, conventional generation, and energy storage technologies to meet cost savings and energy performance goals, including the hourly optimal operation of the system.

**NOTE:** The documentation in this wiki is for **_using_ the REopt API and REopt Julia Package**. For documentation on **_developing_ the REopt API** please go [here](https://github.com/NREL/REopt_Lite_API/wiki). For additional documentation on **using and developing the REopt Julia package**, please go [here](https://nrel.github.io/REopt.jl/stable/) (see the REopt API [README](https://github.com/NREL/REopt_API) for more information about when and how to use the API vs. Julia package). Also note that the [**REopt Web Tool**](https://reopt.nrel.gov/tool) provides a free interface for interactively setting up input parameters, and can meet most users' needs. 

Please use the [Discussions](https://github.com/NREL/REopt-API-Analysis/discussions) page for general usage questions.

## Outline of this Wiki:
**Using the REopt API (V3+)**
1. [Get API key and setup local environment](https://github.com/NREL/REopt-Analysis-Scripts/wiki/1.-Get-API-key-and-setup-local-environment)
2. [Run analyses using the API](https://github.com/NREL/REopt-Analysis-Scripts/wiki/2.-Run-analyses-using-the-API)
3. [V3 input and output changes](https://github.com/NREL/REopt-Analysis-Scripts/wiki/3.-V3-input-and-output-changes)
4. [API endpoints](https://github.com/NREL/REopt-Analysis-Scripts/wiki/4.-API-endpoints)
5. [Custom Electric Rates](https://github.com/NREL/REopt-Analysis-Scripts/wiki/5.-Custom-Electric-Rates)
6. [Common Errors](https://github.com/NREL/REopt-Analysis-Scripts/wiki/6.-Common-Errors)

**Using the REopt Julia Package**

7. [Scripts to use the REopt Julia Package](https://github.com/NREL/REopt-Analysis-Scripts/wiki/7.-Scripts-to-use-the-REopt-Julia-Package)

**Deprecated: Using the V1-V2 REopt API**

8. [V2 "job" inputs and outputs](https://github.com/NREL/REopt-Analysis-Scripts/wiki/8.-Deprecated:-V2-%22job%22-inputs-and-outputs)
9. [V2 endpoints](https://github.com/NREL/REopt-Analysis-Scripts/wiki/9.-Deprecated:-v2-Endpoints)

>  **NOTE**: The REopt web tool has dropped “Lite” from its name to better reflect its status as a comprehensive techno-economic optimization tool that evaluates the economics of distributed solar, wind, battery storage, combined heat and power, geothermal heat pumps, modeled greenhouse gas reductions, and more. Read about [REopt's evolution](https://www.nrel.gov/news/program/2022/reopt-is-not-lite-anymore.html).
