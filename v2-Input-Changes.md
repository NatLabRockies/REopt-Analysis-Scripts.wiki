
- flattened the input/output structure (i.e. everything that was in Site is now at top level, as well as Site)
- no longer have to set max_kw=0 to turn off technology
- removed *_us_dollars* from inputs/outputs
- moved any inputs that are not needed for REopt optimization to Scenario
    - moved Site.address to Scenario
- removed Site attributes that are not used
    - Site.elevation_ft
    - Site.outdoor_air_temp_degF
- Financial.total_om_costs and Financial.year_one_om_costs -> *_after_tax appended to name for clarity
- moved power and energy outputs related to the grid from ElectricTariff to ElectricUtility
- `existing_gen_*` Generator outputs now just have `_bau` appended to the name (removed `existing_gen_`)
- remove "_series" from cashflow outputs
- irr_pct -> internal_rate_of_return
- resilience_check_flag -> bau_critical_load_met
- remove year_one_power_production_series_kw for all techs (b/c it is the sum of other outputs and we want to cut down on the 
    amount of data in every response)
- existing_pv_om_cost -> PV.total_om_cost_bau
- average_yearly_* outputs -> average_annual_* (we had a mix before)
- if `_bau` was not at end of name it is now (eg. average_yearly_energy_produced_bau_kwh -> average_yearly_energy_producedkwh_bau
- initial_capital_costs -> initial_capital_costs_before_incentives

