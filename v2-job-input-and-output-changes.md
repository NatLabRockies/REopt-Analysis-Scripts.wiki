# Structural Simplifications

## From nested to flat structure
The inputs and outputs structures in v1 are "nested", like so:
```
{
  "Scenario": {
    "timeout_seconds": 400,
    "Site": {
      "latitude": 30.1,
      ...,
      "PV": {
        ...
      }
      ...
    }
  }
}
```
where the `PV` is within `Site`, and the `Site` is within the `Scenario`.

In v2 the input and output JSON structure has been "flattened" like so:
```
{
  "Scenario": {
    "timeout_seconds": 400
  },
  "Site": {
      "latitude": 30.1,
      ...
  },
  "PV": {
    ...
  }
  ...
}
```
such that no capital case keys are contained within another capital case key.

## No longer have to set `max_kw=0` to "turn off" technology
In v1, to exclude `Wind` from the candidate technologies one would have to explicitly set its `max_kw=0` like so:
```
{
  "Scenario": {
    ...
    "Site": {
      ...,
      "Wind": {
        "max_kw": 0
      }
      ...
    }
  }
}
```
In v2, simply excluding the "Wind" key from the job POST will exclude `Wind` from the optimization. 

# Name clarifications and simplifications

<!-- TODO AFTER DEPLOY DEV
The latest v2 inputs and outputs format for the `job` endpoint can be retrieved from the API via:
- **Inputs**: https://developer.nrel.gov/api/reopt/dev/job/inputs?api_key=demo_key
- **Outputs**: https://developer.nrel.gov/api/reopt/dev/job/inputs?api_key=demo_key
-->

- `LoadProfile` -> `ElectricLoad`
- new `ElectricUtility` input structure for outage related inputs, net metering and interconnection limits
- new `Settings` input structure for high level input values (moved from `Scenario`) such as:
    - timeout_seconds
    - time_steps_per_hour
    - optimality_tolerance
    - add_soc_incentive
- moved any inputs that are not needed for REopt optimization to `Scenario`
    - moved `Site.address` to `Scenario`
- removed Site attributes that are not used
    - Site.elevation_ft
    - Site.outdoor_air_temp_degF
- moved power and energy outputs related to the grid from `ElectricTariff` to `ElectricUtility`
- removed *`_us_dollars`* from inputs/outputs
- changed all output keys starting with "total_" or "net_" to "lifecycle_" (except "net_present_cost")
- `Financial.total_om_costs` and `Financial.year_one_om_costs` -> *`_after_tax` appended to name for clarity
- `existing_gen_*` Generator outputs now just have `_bau` appended to the name (removed `existing_gen_`)
- existing_pv_om_cost -> PV.total_om_cost_bau
- remove `_series` from cashflow outputs
- `irr_pct` -> `internal_rate_of_return`
- `resilience_check_flag` -> `bau_critical_load_met`
- remove `year_one_power_production_series_kw` for all techs (b/c it is the sum of other outputs and we want to cut down on the 
    amount of data in every response)
- `average_yearly_`* outputs -> `average_annual_`* (v1 has a mix of yearly and annual)
- if `_bau` was not at end of name it is now (eg. `average_yearly_energy_produced_bau_kwh` -> `average_yearly_energy_producedkwh_bau`)
- `initial_capital_costs` -> `initial_capital_costs_before_incentives`
- `add_blended_rates_to_urdb_rate` -> `add_monthly_rates_to_urdb_rate`
- `blended_annual_rates_us_dollars_per_kwh` -> `blended_annual_energy_rate`
- `blended_annual_demand_charges_us_dollars_per_kw` -> `blended_annual_demand_rate` (to align with `blended_annual_energy_rate`)

