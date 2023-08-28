This page explains how REopt inputs have changed from legacy REO API to new v3 REopt API. The inputs section details how the inputs processing has changed between legacy REO and v3 REopt API. Users who want to use v3 REopt API will have to set up their input JSON scenarios per the "JOB field parent" and "JOB field name" columns. For example `LoadProfileBoilerFuel` -> `doe_reference_name` field in REO app has moved to `SpaceHeatingLoad` key in the JOB app.

**Key changes to input data field names:**
- Removed “us_dollars” to all applicable cost parameters
     - e.g. `installed_cost_us_dollars_per_kw` -> `installed_cost_per_kw`
- Changed “pct” to “rate_fraction” for all applicable financial parameters, and to “fraction” for other relevant fraction-based inputs. The values were fractions already, just misnamed as pct (percent).
     - e.g. `escalation_pct` -> `escalation_rate_fraction`
     - e.g. `soc_min_pct` -> `soc_min_fraction`

**Key changes to output data field names:**
- Changes “total” to “lifecycle” and specifies “before_tax” versus “after_tax” for each relevant financial output
     - e.g. `total_energy_cost_us_dollars` -> `lifecycle_energy_cost_after_tax`
- Power and thermal production profiles no longer use the “year_one” prefix, and instead just relies on the ending term e.g. “series_[unit]” to specify dispatch arrays
     - e.g. `year_one_to_load_series_kw` -> `electric_to_load_series_kw`
     - e.g. `year_one_thermal_to_load_series_mmbtu_per_hour` -> `thermal_to_load_series_mmbtu_per_hour`
- Spells out “tonnes” for emissions instead of “t”
     - e.g. `lifecycle_emissions_tCO2` -> `lifecycle_emissions_tonnes_CO2`
- Spells out “hour” instead of “hr”, always, instead of inconsistently

# Inputs
| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
AbsorptionChiller | chiller_cop | AbsorptionChiller (Not yet in v3) | cop_thermal
AbsorptionChiller | chiller_elec_cop | AbsorptionChiller (Not yet in v3) | cop_electric
AbsorptionChiller | installed_cost_us_dollars_per_ton | AbsorptionChiller (Not yet in v3) | installed_cost_per_ton
AbsorptionChiller | macrs_bonus_pct | AbsorptionChiller (Not yet in v3) | macrs_bonus_fraction
AbsorptionChiller | macrs_option_years | AbsorptionChiller (Not yet in v3) | macrs_option_years
AbsorptionChiller | max_ton | AbsorptionChiller (Not yet in v3) | max_ton
AbsorptionChiller | min_ton | AbsorptionChiller (Not yet in v3) | min_ton
AbsorptionChiller | om_cost_us_dollars_per_ton | AbsorptionChiller (Not yet in v3) | om_cost_per_ton
--- | (Added in v3) | AbsorptionChiller (Not yet in v3) | om_cost_per_kw
--- | (Added in v3) | AbsorptionChiller (Not yet in v3) | thermal_consumption_hot_water_or_steam
--- | (Added in v3) | AbsorptionChiller (Not yet in v3) | chp_prime_mover
NewBoiler | boiler_efficiency | Boiler (Not yet in v3) | efficiency
NewBoiler | can_supply_steam_turbine | Boiler (Not yet in v3) | can_supply_steam_turbine
FuelTariff | newboiler_fuel_type | Boiler (Not yet in v3) | fuel_type
NewBoiler | installed_cost_us_dollars_per_mmbtu_per_hr | Boiler (Not yet in v3) | installed_cost_per_mmbtu_per_hour
NewBoiler | macrs_bonus_pct | Boiler (Not yet in v3) | macrs_bonus_fraction
NewBoiler | macrs_option_years | Boiler (Not yet in v3) | macrs_option_years
NewBoiler | max_mmbtu_per_hr | Boiler (Not yet in v3) | max_mmbtu_per_hour
NewBoiler | min_mmbtu_per_hr | Boiler (Not yet in v3) | min_mmbtu_per_hour
NewBoiler | om_cost_us_dollars_per_mmbtu | Boiler (Not yet in v3) | om_cost_per_mmbtu
NewBoiler | om_cost_us_dollars_per_mmbtu_per_hr | Boiler (Not yet in v3) | om_cost_per_mmbtu_per_hour
FuelTariff | newboiler_fuel_percent_RE | Boiler (Not yet in v3) | In the process of being updated
FuelTariff | newboiler_fuel_blended_annual_rates_us_dollars_per_mmbtu | Boiler (Not yet in v3) | fuel_cost_per_mmbtu
FuelTariff | newboiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu | Boiler (Not yet in v3) | fuel_cost_per_mmbtu
NewBoiler | emissions_factor_lb_CO2_per_mmbtu | Boiler (Not yet in v3) | In the process of being updated
NewBoiler | emissions_factor_lb_NOx_per_mmbtu | Boiler (Not yet in v3) | In the process of being updated
NewBoiler | emissions_factor_lb_PM25_per_mmbtu | Boiler (Not yet in v3) | In the process of being updated
NewBoiler | emissions_factor_lb_SO2_per_mmbtu | Boiler (Not yet in v3) | In the process of being updated
CHP | can_curtail | CHP | can_curtail
CHP | can_export_beyond_site_load | CHP | can_export_beyond_nem_limit
CHP | can_net_meter | CHP | can_net_meter
CHP | can_supply_steam_turbine | CHP | can_supply_steam_turbine
CHP | can_wholesale | CHP | can_wholesale
CHP | chp_unavailability_periods | CHP | unavailability_periods
CHP | cooling_thermal_factor | CHP | cooling_thermal_factor
CHP | elec_effic_full_load | CHP | electric_efficiency_full_load
CHP | elec_effic_half_load | CHP | electric_efficiency_half_load
CHP | emissions_factor_lb_CO2_per_mmbtu | CHP | emissions_factor_lb_CO2_per_mmbtu
CHP | emissions_factor_lb_NOx_per_mmbtu | CHP | emissions_factor_lb_NOx_per_mmbtu
CHP | emissions_factor_lb_PM25_per_mmbtu | CHP | emissions_factor_lb_PM25_per_mmbtu
CHP | emissions_factor_lb_SO2_per_mmbtu | CHP | emissions_factor_lb_SO2_per_mmbtu
CHP | federal_itc_pct | CHP | federal_itc_fraction
CHP | federal_rebate_us_dollars_per_kw | CHP | federal_rebate_per_kw
CHP | installed_cost_us_dollars_per_kw | CHP | installed_cost_per_kw
CHP | macrs_bonus_pct | CHP | macrs_bonus_fraction
CHP | macrs_itc_reduction | CHP | macrs_itc_reduction
CHP | macrs_option_years | CHP | macrs_option_years
CHP | max_kw | CHP | max_kw
CHP | min_allowable_kw | CHP | min_allowable_kw
CHP | min_kw | CHP | min_kw
CHP | min_turn_down_pct | CHP | min_turn_down_fraction
CHP | om_cost_us_dollars_per_hr_per_kw_rated | CHP | om_cost_per_hr_per_kw_rated
CHP | om_cost_us_dollars_per_kw | CHP | om_cost_per_kw
CHP | om_cost_us_dollars_per_kwh | CHP | om_cost_per_kwh
CHP | pbi_max_us_dollars | CHP | production_incentive_max_benefit
CHP | pbi_system_max_kw | CHP | production_incentive_max_kw
CHP | pbi_us_dollars_per_kwh | CHP | production_incentive_per_kwh
CHP | pbi_years | CHP | production_incentive_years
CHP | prime_mover | CHP | prime_mover
CHP | size_class | CHP | size_class
CHP | state_ibi_max_us_dollars | CHP | state_ibi_max
CHP | state_ibi_pct | CHP | state_ibi_fraction
CHP | state_rebate_max_us_dollars | CHP | state_rebate_max
CHP | state_rebate_us_dollars_per_kw | CHP | state_rebate_per_kw
CHP | supplementary_firing_capital_cost_per_kw | CHP | supplementary_firing_capital_cost_per_kw
CHP | supplementary_firing_efficiency | CHP | supplementary_firing_efficiency
CHP | supplementary_firing_max_steam_ratio | CHP | supplementary_firing_max_steam_ratio
CHP | tech_size_for_cost_curve | CHP | tech_sizes_for_cost_curve
CHP | thermal_effic_full_load | CHP | thermal_efficiency_full_load
CHP | thermal_effic_half_load | CHP | thermal_efficiency_half_load
CHP | utility_ibi_max_us_dollars | CHP | utility_ibi_max
CHP | utility_ibi_pct | CHP | utility_ibi_fraction
CHP | utility_rebate_max_us_dollars | CHP | utility_rebate_max
CHP | utility_rebate_us_dollars_per_kw | CHP | utility_rebate_per_kw
ElectricTariff | chp_does_not_reduce_demand_charges | CHP | reduces_demand_charges
ElectricTariff | chp_standby_rate_us_dollars_per_kw_per_month | CHP | standby_rate_per_kw_per_month
FuelTariff | chp_fuel_percent_RE | CHP | fuel_renewable_energy_fraction
FuelTariff | chp_fuel_type | CHP | fuel_type
CHP | derate_slope_pct_per_degF | --- | (Removed in v3)
CHP | derate_start_temp_degF | --- | (Removed in v3)
CHP | max_derate_factor | --- | (Removed in v3)
CHP | use_default_derate | --- | (Removed in v3)
FuelTariff | chp_fuel_blended_annual_rates_us_dollars_per_mmbtu | CHP | fuel_cost_per_mmbtu
FuelTariff | chp_fuel_blended_monthly_rates_us_dollars_per_mmbtu | CHP | fuel_cost_per_mmbtu
ColdTES | chilled_supply_water_temp_degF | ColdThermalStorage | cool_water_temp_degF
ColdTES | installed_cost_us_dollars_per_gal | ColdThermalStorage | installed_cost_per_gal
ColdTES | internal_efficiency_pct | ColdThermalStorage | internal_efficiency_fraction
ColdTES | macrs_bonus_pct | ColdThermalStorage | macrs_bonus_fraction
--- | (Added in v3) | ColdThermalStorage | macrs_itc_reduction
ColdTES | macrs_option_years | ColdThermalStorage | macrs_option_years
ColdTES | max_gal | ColdThermalStorage | max_gal
ColdTES | min_gal | ColdThermalStorage | min_gal
ColdTES | om_cost_us_dollars_per_gal | ColdThermalStorage | om_cost_per_gal
ColdTES | soc_init_pct | ColdThermalStorage | soc_init_fraction
ColdTES | soc_min_pct | ColdThermalStorage | soc_min_fraction
--- | (Added in v3) | ColdThermalStorage | total_itc_fraction
--- | (Added in v3) | ColdThermalStorage | total_rebate_per_kwh
ColdTES | thermal_decay_rate_fraction | ColdThermalStorage | thermal_decay_rate_fraction
ColdTES | warmed_return_water_temp_degF | ColdThermalStorage | hot_water_temp_degF
LoadProfileChillerThermal | doe_reference_name | CoolingLoad | doe_reference_name
LoadProfileChillerThermal | doe_reference_name | CoolingLoad | blended_doe_reference_names
LoadProfileChillerThermal | percent_share | CoolingLoad | blended_doe_reference_percents
LoadProfileChillerThermal | annual_tonhour | CoolingLoad | annual_tonhour
LoadProfileChillerThermal | monthly_tonhour | CoolingLoad | monthly_tonhour
LoadProfileChillerThermal | loads_ton | CoolingLoad | thermal_loads_ton
LoadProfileChillerThermal | annual_fraction | CoolingLoad | annual_fraction_of_electric_load
LoadProfileChillerThermal | monthly_fraction | CoolingLoad | monthly_fractions_of_electric_load
LoadProfileChillerThermal | loads_fraction | CoolingLoad | per_time_step_fractions_of_electric_load
--- | (Added in v3) | DomesticHotWaterLoad | annual_mmbtu
--- | (Added in v3) | DomesticHotWaterLoad | blended_doe_reference_names
--- | (Added in v3) | DomesticHotWaterLoad | blended_doe_reference_percents
--- | (Added in v3) | DomesticHotWaterLoad | doe_reference_name
--- | (Added in v3) | DomesticHotWaterLoad | fuel_loads_mmbtu_per_hour
--- | (Added in v3) | DomesticHotWaterLoad | monthly_mmbtu
--- | (Added in v3) | DomesticHotWaterLoad | addressable_load_fraction
LoadProfileBoilerFuel | addressable_load_fraction | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3 API, only one input used for the Webtool)
LoadProfile | annual_kwh | ElectricLoad | annual_kwh
--- | (Added in v3) | ElectricLoad | blended_doe_reference_names
--- | (Added in v3) | ElectricLoad | city
LoadProfile | critical_load_pct | ElectricLoad | critical_load_fraction
LoadProfile | critical_loads_kw | ElectricLoad | critical_loads_kw
LoadProfile | critical_loads_kw_is_net | ElectricLoad | critical_loads_kw_is_net
LoadProfile | doe_reference_name | ElectricLoad | doe_reference_name
LoadProfile | loads_kw | ElectricLoad | loads_kw
LoadProfile | loads_kw_is_net | ElectricLoad | loads_kw_is_net
LoadProfile | min_load_met_pct | ElectricLoad | min_load_met_annual_fraction
LoadProfile | monthly_totals_kwh | ElectricLoad | monthly_totals_kwh
LoadProfile | sr_required_pct | ElectricLoad | operating_reserve_required_fraction
LoadProfile | outage_is_major_event | --- | (Removed in v3)
LoadProfile | percent_share | ElectricLoad | blended_doe_reference_percents
LoadProfile | year | ElectricLoad | year
LoadProfile | outage_end_hour | --- | (Removed in v3)
LoadProfile | outage_start_hour | --- | (Removed in v3)
Storage | battery_replacement_year | ElectricStorage | battery_replacement_year
Storage | canGridCharge | ElectricStorage | can_grid_charge
Storage | installed_cost_us_dollars_per_kw | ElectricStorage | installed_cost_per_kw
Storage | installed_cost_us_dollars_per_kwh | ElectricStorage | installed_cost_per_kwh
Storage | internal_efficiency_pct | ElectricStorage | internal_efficiency_fraction
Storage | inverter_efficiency_pct | ElectricStorage | inverter_efficiency_fraction
Storage | inverter_replacement_year | ElectricStorage | inverter_replacement_year
Storage | macrs_bonus_pct | ElectricStorage | macrs_bonus_fraction
Storage | macrs_itc_reduction | ElectricStorage | macrs_itc_reduction
Storage | macrs_option_years | ElectricStorage | macrs_option_years
Storage | max_kw | ElectricStorage | max_kw
Storage | max_kwh | ElectricStorage | max_kwh
Storage | min_kw | ElectricStorage | min_kw
Storage | min_kwh | ElectricStorage | min_kwh
Storage | rectifier_efficiency_pct | ElectricStorage | rectifier_efficiency_fraction
Storage | replace_cost_us_dollars_per_kw | ElectricStorage | replace_cost_per_kw
Storage | replace_cost_us_dollars_per_kwh | ElectricStorage | replace_cost_per_kwh
Storage | soc_init_pct | ElectricStorage | soc_init_fraction
Storage | soc_min_pct | ElectricStorage | soc_min_fraction
Storage | total_itc_pct | ElectricStorage | total_itc_fraction
Storage | total_rebate_us_dollars_per_kw | ElectricStorage | total_rebate_per_kw
Storage | total_rebate_us_dollars_per_kwh | ElectricStorage | total_rebate_per_kwh
--- | (Added in v3) | ElectricStorage (Not yet in v3) | charge_efficiency
--- | (Added in v3) | ElectricStorage (Not yet in v3) | discharge_efficiency
--- | (Added in v3) | ElectricStorage (Not yet in v3) | grid_charge_efficiency
--- | (Added in v3) | ElectricStorage (Not yet in v3) | model_degradation
--- | (Added in v3) | ElectricStorage (Not yet in v3) | degradation
--- | (Added in v3) | ElectricStorage (Not yet in v3) | minimum_avg_soc_fraction
ElectricTariff | add_blended_rates_to_urdb_rate | ElectricTariff | add_monthly_rates_to_urdb_rate
ElectricTariff | add_tou_energy_rates_to_urdb_rate | ElectricTariff | add_tou_energy_rates_to_urdb_rate
ElectricTariff | blended_annual_demand_charges_us_dollars_per_kw | ElectricTariff | blended_annual_demand_rate
ElectricTariff | blended_annual_rates_us_dollars_per_kwh | ElectricTariff | blended_annual_energy_rate
ElectricTariff | blended_monthly_demand_charges_us_dollars_per_kw | ElectricTariff | monthly_demand_rates
ElectricTariff | blended_monthly_rates_us_dollars_per_kwh | ElectricTariff | monthly_energy_rates
ElectricTariff | coincident_peak_load_active_timesteps | ElectricTariff | coincident_peak_load_active_time_steps
ElectricTariff | coincident_peak_load_charge_us_dollars_per_kw | ElectricTariff | coincident_peak_load_charge_per_kw
--- | (Added in v3) | ElectricTariff (Not yet in v3) | demand_lookback_months
--- | (Added in v3) | ElectricTariff (Not yet in v3) | demand_lookback_percent
--- | (Added in v3) | ElectricTariff (Not yet in v3) | demand_lookback_range
ElectricTariff | wholesale_rate_above_site_load_us_dollars_per_kwh | ElectricTariff | export_rate_beyond_net_metering_limit
--- | (Added in v3) | ElectricTariff (Not yet in v3) | remove_tiers
ElectricTariff | tou_energy_rates_us_dollars_per_kwh | ElectricTariff | tou_energy_rates_per_kwh
ElectricTariff | urdb_label | ElectricTariff | urdb_label
ElectricTariff | urdb_rate_name | ElectricTariff | urdb_rate_name
ElectricTariff | urdb_response | ElectricTariff | urdb_response
ElectricTariff | urdb_utility_name | ElectricTariff | urdb_utility_name
ElectricTariff | wholesale_rate_us_dollars_per_kwh | ElectricTariff | wholesale_rate
ElectricTariff | emissions_factor_CO2_pct_decrease | ElectricUtility | emissions_factor_CO2_decrease_fraction
ElectricTariff | emissions_factor_NOx_pct_decrease | ElectricUtility | emissions_factor_NOx_decrease_fraction
ElectricTariff | emissions_factor_PM25_pct_decrease | ElectricUtility | emissions_factor_PM25_decrease_fraction
ElectricTariff | emissions_factor_series_lb_CO2_per_kwh | ElectricUtility | emissions_factor_series_lb_CO2_per_kwh
ElectricTariff | emissions_factor_series_lb_NOx_per_kwh | ElectricUtility | emissions_factor_series_lb_NOx_per_kwh
ElectricTariff | emissions_factor_series_lb_PM25_per_kwh | ElectricUtility | emissions_factor_series_lb_PM25_per_kwh
ElectricTariff | emissions_factor_series_lb_SO2_per_kwh | ElectricUtility | emissions_factor_series_lb_SO2_per_kwh
ElectricTariff | emissions_factor_SO2_pct_decrease | ElectricUtility | emissions_factor_SO2_decrease_fraction
--- | (Added in v3) | ElectricUtility | emissions_region
ElectricTariff | interconnection_limit_kw | ElectricUtility | interconnection_limit_kw
ElectricTariff | net_metering_limit_kw | ElectricUtility | net_metering_limit_kw
LoadProfile | outage_end_time_step | ElectricUtility | outage_end_time_step
LoadProfile | outage_start_time_step | ElectricUtility | outage_start_time_step
--- | (Added in v3) | ElectricUtility | allow_simultaneous_export_import
--- | (Added in v3) | ElectricUtility | outage_start_time_steps
--- | (Added in v3) | ElectricUtility | outage_durations
--- | (Added in v3) | ElectricUtility | outage_probabilities
--- | (Added in v3) | ExistingBoiler (Not yet in v3) | max_heat_demand_kw
Boiler | boiler_efficiency | ExistingBoiler | efficiency
Boiler | can_supply_steam_turbine | ExistingBoiler (Not yet in v3) | can_supply_steam_turbine
Boiler | emissions_factor_lb_CO2_per_mmbtu | ExistingBoiler | emissions_factor_lb_CO2_per_mmbtu
Boiler | emissions_factor_lb_NOx_per_mmbtu | ExistingBoiler | emissions_factor_lb_NOx_per_mmbtu
Boiler | emissions_factor_lb_PM25_per_mmbtu | ExistingBoiler | emissions_factor_lb_PM25_per_mmbtu
Boiler | emissions_factor_lb_SO2_per_mmbtu | ExistingBoiler | emissions_factor_lb_SO2_per_mmbtu
FuelTariff | boiler_fuel_blended_annual_rates_us_dollars_per_mmbtu | ExistingBoiler | fuel_cost_per_mmbtu
FuelTariff | boiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu | ExistingBoiler | fuel_cost_per_mmbtu
Boiler | existing_boiler_production_type_steam_or_hw | ExistingBoiler | production_type
Boiler | max_thermal_factor_on_peak_load | ExistingBoiler | max_thermal_factor_on_peak_load
FuelTariff | existing_boiler_fuel_type | ExistingBoiler | fuel_type
FuelTariff | boiler_fuel_percent_RE | ExistingBoiler | fuel_renewable_energy_fraction
ElectricChiller | max_thermal_factor_on_peak_load | ExistingChiller | max_thermal_factor_on_peak_load
--- | (Added in v3) | ExistingChiller | loads_kw_thermal
LoadProfileChillerThermal | chiller_cop | ExistingChiller | cop
Financial | analysis_years | Financial | analysis_years
Financial | boiler_fuel_escalation_pct | Financial | existing_boiler_fuel_cost_escalation_rate_fraction
Financial | chp_fuel_escalation_pct | Financial | chp_fuel_cost_escalation_rate_fraction
Financial | co2_cost_escalation_pct | Financial | CO2_cost_escalation_rate_fraction
Financial | co2_cost_us_dollars_per_tonne | Financial | CO2_cost_per_tonne
Financial | escalation_pct | Financial | elec_cost_escalation_rate_fraction
Financial | generator_fuel_escalation_pct | Financial | generator_fuel_cost_escalation_rate_fraction
Financial | microgrid_upgrade_cost_pct | Financial | microgrid_upgrade_cost_fraction
Financial | newboiler_fuel_escalation_pct | Financial | boiler_fuel_cost_escalation_rate_fraction
Financial | nox_cost_escalation_pct | Financial | NOx_cost_escalation_rate_fraction
Financial | nox_cost_us_dollars_per_tonne_grid | Financial | NOx_grid_cost_per_tonne
Financial | nox_cost_us_dollars_per_tonne_onsite_fuelburn | Financial | NOx_onsite_fuelburn_cost_per_tonne
Financial | offtaker_discount_pct | Financial | offtaker_discount_rate_fraction
Financial | offtaker_tax_pct | Financial | offtaker_tax_rate_fraction
Financial | other_annual_costs_us_dollars_per_year | Financial | offgrid_other_annual_costs
Financial | other_capital_costs_us_dollars | Financial | offgrid_other_capital_costs
Financial | om_cost_escalation_pct | Financial | om_cost_escalation_rate_fraction
Financial | owner_discount_pct | Financial | owner_discount_rate_fraction
Financial | owner_tax_pct | Financial | owner_tax_rate_fraction
Financial | pm25_cost_escalation_pct | Financial | PM25_cost_escalation_rate_fraction
Financial | pm25_cost_us_dollars_per_tonne_grid | Financial | PM25_grid_cost_per_tonne
Financial | pm25_cost_us_dollars_per_tonne_onsite_fuelburn | Financial | PM25_onsite_fuelburn_cost_per_tonne
Financial | so2_cost_escalation_pct | Financial | SO2_cost_escalation_rate_fraction
Financial | so2_cost_us_dollars_per_tonne_grid | Financial | SO2_grid_cost_per_tonne
Financial | so2_cost_us_dollars_per_tonne_onsite_fuelburn | Financial | SO2_onsite_fuelburn_cost_per_tonne
Financial | third_party_ownership | Financial | third_party_ownership
Financial | value_of_lost_load_us_dollars_per_kwh | Financial | value_of_lost_load_per_kwh
--- | (Added in v3) | FlexibleHVAC | system_matrix
--- | (Added in v3) | FlexibleHVAC | input_matrix
--- | (Added in v3) | FlexibleHVAC | exogenous_inputs
--- | (Added in v3) | FlexibleHVAC | control_node
--- | (Added in v3) | FlexibleHVAC | initial_temperatures
--- | (Added in v3) | FlexibleHVAC | temperature_upper_bound_degC
--- | (Added in v3) | FlexibleHVAC | temperature_lower_bound_degC
--- | (Added in v3) | FlexibleHVAC | installed_cost
Generator | can_curtail | Generator | can_curtail
Generator | can_export_beyond_site_load | Generator | can_export_beyond_nem_limit
Generator | can_net_meter | Generator | can_net_meter
Generator | can_wholesale | Generator | can_wholesale
Generator | diesel_fuel_cost_us_dollars_per_gallon | Generator | fuel_cost_per_gallon
Generator | emissions_factor_lb_CO2_per_gal | Generator | emissions_factor_lb_CO2_per_gal
Generator | emissions_factor_lb_NOx_per_gal | Generator | emissions_factor_lb_NOx_per_gal
Generator | emissions_factor_lb_PM25_per_gal | Generator | emissions_factor_lb_PM25_per_gal
Generator | emissions_factor_lb_SO2_per_gal | Generator | emissions_factor_lb_SO2_per_gal
Generator | existing_kw | Generator | existing_kw
Generator | federal_itc_pct | Generator | federal_itc_fraction
Generator | federal_rebate_us_dollars_per_kw | Generator | federal_rebate_per_kw
Generator | fuel_avail_gal | Generator | fuel_avail_gal
Generator | fuel_intercept_gal_per_hr | Generator | electric_efficiency_half_load
Generator | fuel_slope_gal_per_kwh | Generator | electric_efficiency_full_load
Generator | generator_fuel_percent_RE | Generator | fuel_renewable_energy_fraction
Generator | generator_only_runs_during_grid_outage | Generator | only_runs_during_grid_outage
Generator | installed_cost_us_dollars_per_kw | Generator | installed_cost_per_kw
Generator | macrs_bonus_pct | Generator | macrs_bonus_fraction
Generator | macrs_itc_reduction | Generator | macrs_itc_reduction
Generator | macrs_option_years | Generator | macrs_option_years
Generator | max_kw | Generator | max_kw
Generator | min_kw | Generator | min_kw
Generator | min_turn_down_pct | Generator | min_turn_down_fraction
Generator | om_cost_us_dollars_per_kw | Generator | om_cost_per_kw
Generator | om_cost_us_dollars_per_kwh | Generator | om_cost_per_kwh
Generator | pbi_max_us_dollars | Generator | production_incentive_max_benefit
Generator | pbi_system_max_kw | Generator | production_incentive_max_kw
Generator | pbi_us_dollars_per_kwh | Generator | production_incentive_per_kwh
Generator | pbi_years | Generator | production_incentive_years
--- | (Added in v3) | Generator | replace_cost_per_kw
Generator | generator_sells_energy_back_to_grid | Generator | sells_energy_back_to_grid
Generator | state_ibi_max_us_dollars | Generator | state_ibi_max
Generator | state_ibi_pct | Generator | state_ibi_fraction
Generator | state_rebate_max_us_dollars | Generator | state_rebate_max
Generator | state_rebate_us_dollars_per_kw | Generator | state_rebate_per_kw
Generator | useful_life_years | Generator | replacement_year
Generator | utility_ibi_max_us_dollars | Generator | utility_ibi_max
Generator | utility_ibi_pct | Generator | utility_ibi_fraction
Generator | utility_rebate_max_us_dollars | Generator | utility_rebate_max
Generator | utility_rebate_us_dollars_per_kw | Generator | utility_rebate_per_kw
GHP | building_sqft | GHP (Not yet in v3) | building_sqft
GHP | can_serve_dhw | GHP (Not yet in v3) | can_serve_dhw
GHP | cooling_efficiency_thermal_factor | GHP (Not yet in v3) | cooling_efficiency_thermal_factor
GHP | federal_itc_pct | GHP (Not yet in v3) | federal_itc_fraction
GHP | federal_rebate_us_dollars_per_ton | GHP (Not yet in v3) | federal_rebate_per_ton
GHP | ghpghx_inputs | GHP (Not yet in v3) |  
GHP | ghpghx_response_uuids | GHP (Not yet in v3) |  
GHP | ghpghx_responses | GHP (Not yet in v3) |  
GHP | heatpump_capacity_sizing_factor_on_peak_load | GHP (Not yet in v3) | heatpump_capacity_sizing_factor_on_peak_load
GHP | installed_cost_building_hydronic_loop_us_dollars_per_sqft | GHP (Not yet in v3) | installed_cost_building_hydronic_loop_per_sqft
GHP | installed_cost_ghx_us_dollars_per_ft | GHP (Not yet in v3) | installed_cost_ghx_per_ft
GHP | installed_cost_heatpump_us_dollars_per_ton | GHP (Not yet in v3) | installed_cost_heatpump_per_ton
GHP | macrs_bonus_pct | GHP (Not yet in v3) | macrs_bonus_fraction
GHP | macrs_itc_reduction | GHP (Not yet in v3) | macrs_itc_reduction
GHP | macrs_option_years | GHP (Not yet in v3) | macrs_option_years
GHP | om_cost_us_dollars_per_sqft_year | GHP (Not yet in v3) | om_cost_per_sqft_year
GHP | require_ghp_purchase | GHP (Not yet in v3) | require_ghp_purchase
GHP | space_heating_efficiency_thermal_factor | GHP (Not yet in v3) | space_heating_efficiency_thermal_factor
GHP | state_ibi_max_us_dollars | GHP (Not yet in v3) | state_ibi_max
GHP | state_ibi_pct | GHP (Not yet in v3) | state_ibi_fraction
GHP | state_rebate_max_us_dollars | GHP (Not yet in v3) | state_rebate_max
GHP | state_rebate_us_dollars_per_ton | GHP (Not yet in v3) | state_rebate_per_ton
GHP | utility_ibi_max_us_dollars | GHP (Not yet in v3) | utility_ibi_max
GHP | utility_ibi_pct | GHP (Not yet in v3) | utility_ibi_fraction
GHP | utility_rebate_max_us_dollars | GHP (Not yet in v3) | utility_rebate_max
GHP | utility_rebate_us_dollars_per_ton | GHP (Not yet in v3) | utility_rebate_per_ton
--- | (Added in v3) | GHP (Not yet in v3) | ghpghx_response
--- | (Added in v3) | GHP (Not yet in v3) | federal_rebate_per_kw
--- | (Added in v3) | GHP (Not yet in v3) | state_rebate_per_kw
--- | (Added in v3) | GHP (Not yet in v3) | utility_rebate_per_kw
--- | (Added in v3) | GHP (Not yet in v3) | heating_thermal_kw
--- | (Added in v3) | GHP (Not yet in v3) | cooling_thermal_kw
--- | (Added in v3) | GHP (Not yet in v3) | yearly_electric_consumption_kw
--- | (Added in v3) | GHP (Not yet in v3) | peak_combined_heatpump_thermal_ton
--- | (Added in v3) | GHP (Not yet in v3) | tech_sizes_for_cost_curve
--- | (Added in v3) | GHP (Not yet in v3) | installed_cost_per_kw
--- | (Added in v3) | GHP (Not yet in v3) | heatpump_capacity_ton
--- | (Added in v3) | GHP (Not yet in v3) | installed_cost
--- | (Added in v3) | GHP (Not yet in v3) | om_cost_year_one
HotTES | cooled_return_water_temp_degF | HotThermalStorage | cool_water_temp_degF
HotTES | hot_supply_water_temp_degF | HotThermalStorage | hot_water_temp_degF
HotTES | installed_cost_us_dollars_per_gal | HotThermalStorage | installed_cost_per_gal
HotTES | internal_efficiency_pct | HotThermalStorage | internal_efficiency_fraction
HotTES | macrs_bonus_pct | HotThermalStorage | macrs_bonus_fraction
--- | (Added in v3) | HotThermalStorage | macrs_itc_reduction
HotTES | macrs_option_years | HotThermalStorage | macrs_option_years
HotTES | max_gal | HotThermalStorage | max_gal
HotTES | min_gal | HotThermalStorage | min_gal
HotTES | om_cost_us_dollars_per_gal | HotThermalStorage | om_cost_per_gal
HotTES | soc_init_pct | HotThermalStorage | soc_init_fraction
HotTES | soc_min_pct | HotThermalStorage | soc_min_fraction
HotTES | thermal_decay_rate_fraction | HotThermalStorage | thermal_decay_rate_fraction
--- | (Added in v3) | HotThermalStorage | total_itc_fraction
--- | (Added in v3) | HotThermalStorage | total_rebate_per_kwh
Scenario | description | Meta | description
Site | address | Meta | address
PV | array_type | PV | array_type
PV | azimuth | PV | azimuth
PV | can_curtail | PV | can_curtail
PV | can_export_beyond_site_load | PV | can_export_beyond_nem_limit
PV | can_net_meter | PV | can_net_meter
PV | can_wholesale | PV | can_wholesale
PV | dc_ac_ratio | PV | dc_ac_ratio
PV | degradation_pct | PV | degradation_fraction
PV | existing_kw | PV | existing_kw
PV | federal_itc_pct | PV | federal_itc_fraction
PV | federal_rebate_us_dollars_per_kw | PV | federal_rebate_per_kw
PV | gcr | PV | gcr
PV | installed_cost_us_dollars_per_kw | PV | installed_cost_per_kw
PV | inv_eff | PV | inv_eff
PV | location | PV | location
PV | losses | PV | losses
PV | macrs_bonus_pct | PV | macrs_bonus_fraction
PV | macrs_itc_reduction | PV | macrs_itc_reduction
PV | macrs_option_years | PV | macrs_option_years
PV | max_kw | PV | max_kw
PV | min_kw | PV | min_kw
PV | module_type | PV | module_type
PV | om_cost_us_dollars_per_kw | PV | om_cost_per_kw
PV | sr_required_pct | PV | operating_reserve_required_fraction
PV | pbi_max_us_dollars | PV | production_incentive_max_benefit
PV | pbi_system_max_kw | PV | production_incentive_max_kw
PV | pbi_us_dollars_per_kwh | PV | production_incentive_per_kwh
PV | pbi_years | PV | production_incentive_years
PV | prod_factor_series_kw | PV | production_factor_series
PV | pv_name | PV | name
PV | radius | PV | radius
PV | state_ibi_max_us_dollars | PV | state_ibi_max
PV | state_ibi_pct | PV | state_ibi_fraction
PV | state_rebate_max_us_dollars | PV | state_rebate_max
PV | state_rebate_us_dollars_per_kw | PV | state_rebate_per_kw
PV | tilt | PV | tilt
PV | utility_ibi_max_us_dollars | PV | utility_ibi_max
PV | utility_ibi_pct | PV | utility_ibi_fraction
PV | utility_rebate_max_us_dollars | PV | utility_rebate_max
PV | utility_rebate_us_dollars_per_kw | PV | utility_rebate_per_kw
--- | (Added in v3) | PV (Not yet in v3) | kw_per_square_foot
--- | (Added in v3) | PV (Not yet in v3) | acres_per_kw
Scenario | optimality_tolerance_techs | Settings | optimality_tolerance
Scenario | optimality_tolerance_bau | Settings | optimality_tolerance
  |   | Settings | run_bau
Scenario | add_soc_incentive | Settings | add_soc_incentive
Scenario | include_climate_in_objective | Settings | include_climate_in_objective
Scenario | include_health_in_objective | Settings | include_health_in_objective
Scenario | off_grid_flag | Settings | off_grid_flag
Scenario | time_steps_per_hour | Settings | time_steps_per_hour
Scenario | timeout_seconds | Settings | timeout_seconds
Scenario | user_uuid | APIMeta | user_uuid
Scenario | webtool_uuid | APIMeta | webtool_uuid
Site | co2_emissions_reduction_max_pct | Site | CO2_emissions_reduction_max_fraction
Site | co2_emissions_reduction_min_pct | Site | CO2_emissions_reduction_min_fraction
Site | include_exported_elec_emissions_in_total | Site | include_exported_elec_emissions_in_total
Site | include_exported_renewable_electricity_in_total | Site | include_exported_renewable_electricity_in_total
Site | land_acres | Site | land_acres
Site | latitude | Site | latitude
Site | longitude | Site | longitude
Site | renewable_electricity_max_pct | Site | renewable_electricity_max_fraction
Site | renewable_electricity_min_pct | Site | renewable_electricity_min_fraction
Site | roof_squarefeet | Site | roof_squarefeet
Site | elevation_ft | --- | (Removed in v3)
Site | outdoor_air_temp_degF | --- | (Removed in v3)
--- | (Added in v3) | Site | min_resil_time_steps
--- | (Added in v3) | Site | mg_tech_sizes_equal_grid_sizes
--- | (Added in v3) | Site | node
--- | (Added in v3) | Site | bau_emissions_lb_CO2_per_year
--- | (Added in v3) | Site | bau_grid_emissions_lb_CO2_per_year
--- | (Added in v3) | SpaceHeatingLoad | annual_mmbtu
--- | (Added in v3) | SpaceHeatingLoad | doe_reference_name
--- | (Added in v3) | SpaceHeatingLoad | fuel_loads_mmbtu_per_hour
--- | (Added in v3) | SpaceHeatingLoad | monthly_mmbtu
--- | (Added in v3) | SpaceHeatingLoad | blended_doe_reference_names
--- | (Added in v3) | SpaceHeatingLoad | blended_doe_reference_percents
--- | (Added in v3) | SpaceHeatingLoad | addressable_load_fraction
LoadProfileBoilerFuel | annual_mmbtu | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | doe_reference_name | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | loads_mmbtu_per_hour | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | monthly_mmbtu | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | percent_share | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | space_heating_fraction_of_heating_load | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
LoadProfileBoilerFuel | addressable_load_fraction | (Changed in v3) | (Split into SpaceHeatingLoad and   DomesticHotWaterLoad in v3)
SteamTurbine | can_curtail | SteamTurbine (Not yet in v3) | can_curtail
SteamTurbine | can_export_beyond_site_load | SteamTurbine (Not yet in v3) | can_export_beyond_nem_limit
SteamTurbine | can_net_meter | SteamTurbine (Not yet in v3) | can_net_meter
SteamTurbine | can_wholesale | SteamTurbine (Not yet in v3) | can_wholesale
SteamTurbine | electric_produced_to_thermal_consumed_ratio | SteamTurbine (Not yet in v3) | electric_produced_to_thermal_consumed_ratio
SteamTurbine | gearbox_generator_efficiency | SteamTurbine (Not yet in v3) | gearbox_generator_efficiency
SteamTurbine | inlet_steam_pressure_psig | SteamTurbine (Not yet in v3) | inlet_steam_pressure_psig
SteamTurbine | inlet_steam_superheat_degF | SteamTurbine (Not yet in v3) | inlet_steam_superheat_degF
SteamTurbine | inlet_steam_temperature_degF | SteamTurbine (Not yet in v3) | inlet_steam_temperature_degF
SteamTurbine | installed_cost_us_dollars_per_kw | SteamTurbine (Not yet in v3) | installed_cost_per_kw
SteamTurbine | is_condensing | SteamTurbine (Not yet in v3) | is_condensing
SteamTurbine | isentropic_efficiency | SteamTurbine (Not yet in v3) | isentropic_efficiency
SteamTurbine | macrs_bonus_pct | SteamTurbine (Not yet in v3) | macrs_bonus_fraction
SteamTurbine | macrs_option_years | SteamTurbine (Not yet in v3) | macrs_option_years
SteamTurbine | max_kw | SteamTurbine (Not yet in v3) | max_kw
SteamTurbine | min_kw | SteamTurbine (Not yet in v3) | min_kw
SteamTurbine | net_to_gross_electric_ratio | SteamTurbine (Not yet in v3) | net_to_gross_electric_ratio
SteamTurbine | om_cost_us_dollars_per_kw | SteamTurbine (Not yet in v3) | om_cost_per_kw
SteamTurbine | om_cost_us_dollars_per_kwh | SteamTurbine (Not yet in v3) | om_cost_per_kwh
SteamTurbine | outlet_steam_min_vapor_fraction | SteamTurbine (Not yet in v3) | outlet_steam_min_vapor_fraction
SteamTurbine | outlet_steam_pressure_psig | SteamTurbine (Not yet in v3) | outlet_steam_pressure_psig
SteamTurbine | size_class | SteamTurbine (Not yet in v3) | size_class
SteamTurbine | thermal_produced_to_thermal_consumed_ratio | SteamTurbine (Not yet in v3) | thermal_produced_to_thermal_consumed_ratio
Wind | can_curtail | Wind | can_curtail
Wind | can_export_beyond_site_load | Wind | can_export_beyond_nem_limit
Wind | can_net_meter | Wind | can_net_meter
Wind | can_wholesale | Wind | can_wholesale
Wind | federal_itc_pct | Wind | federal_itc_fraction
Wind | federal_rebate_us_dollars_per_kw | Wind | federal_rebate_per_kw
Wind | installed_cost_us_dollars_per_kw | Wind | installed_cost_per_kw
Wind | macrs_bonus_pct | Wind | macrs_bonus_fraction
Wind | macrs_itc_reduction | Wind | macrs_itc_reduction
Wind | macrs_option_years | Wind | macrs_option_years
Wind | max_kw | Wind | max_kw
Wind | min_kw | Wind | min_kw
Wind | om_cost_us_dollars_per_kw | Wind | om_cost_per_kw
--- | (Added in v3) | Wind | operating_reserve_required_fraction
Wind | pbi_max_us_dollars | Wind | production_incentive_max_benefit
Wind | pbi_system_max_kw | Wind | production_incentive_max_kw
Wind | pbi_us_dollars_per_kwh | Wind | production_incentive_per_kwh
Wind | pbi_years | Wind | production_incentive_years
Wind | pressure_atmospheres | Wind | pressure_atmospheres
Wind | prod_factor_series_kw | Wind | production_factor_series
Wind | size_class | Wind | size_class
Wind | state_ibi_max_us_dollars | Wind | state_ibi_max
Wind | state_ibi_pct | Wind | state_ibi_fraction
Wind | state_rebate_max_us_dollars | Wind | state_rebate_max
Wind | state_rebate_us_dollars_per_kw | Wind | state_rebate_per_kw
Wind | temperature_celsius | Wind | temperature_celsius
Wind | utility_ibi_max_us_dollars | Wind | utility_ibi_max
Wind | utility_ibi_pct | Wind | utility_ibi_fraction
Wind | utility_rebate_max_us_dollars | Wind | utility_rebate_max
Wind | utility_rebate_us_dollars_per_kw | Wind | utility_rebate_per_kw
Wind | wind_direction_degrees | Wind | wind_direction_degrees
Wind | wind_meters_per_sec | Wind | wind_meters_per_sec





# Outputs

This section the transition of output JSON between legacy REO and v3 REopt API. Users who consume outputs from v3 REopt API will need to look for parent keys and field names given under "JOB field parent" and "JOB field name" columns.

| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
AbsorptionChiller | size_ton | AbsorptionChiller (Not yet in   v3) | size_ton
AbsorptionChiller | year_one_absorp_chl_electric_consumption_kwh | AbsorptionChiller (Not yet in v3) | annual_electric_consumption_kwh
AbsorptionChiller | year_one_absorp_chl_electric_consumption_series_kw | AbsorptionChiller (Not yet in v3) | electric_consumption_series_kw
AbsorptionChiller | year_one_absorp_chl_thermal_consumption_mmbtu | AbsorptionChiller (Not yet in v3) | annual_thermal_consumption_mmbtu
AbsorptionChiller | year_one_absorp_chl_thermal_consumption_series_mmbtu_per_hr | AbsorptionChiller (Not yet in v3) | thermal_consumption_series_mmbtu_per_hour
AbsorptionChiller | year_one_absorp_chl_thermal_production_tonhr | AbsorptionChiller (Not yet in v3) | annual_thermal_production_tonhour
AbsorptionChiller | year_one_absorp_chl_thermal_to_load_series_ton | AbsorptionChiller (Not yet in v3) | thermal_to_load_series_ton
AbsorptionChiller | year_one_absorp_chl_thermal_to_tes_series_ton | AbsorptionChiller (Not yet in v3) | thermal_to_storage_series_ton
--- | (Added in v3) | AbsorptionChiller (Not yet in v3) | size_kw
Boiler | year_one_boiler_fuel_consumption_mmbtu | ExistingBoiler | annual_fuel_consumption_mmbtu
Boiler | year_one_boiler_fuel_consumption_mmbtu_bau | ExistingBoiler (Not yet   in v3)
Boiler | year_one_boiler_fuel_consumption_series_mmbtu_per_hr | ExistingBoiler | fuel_consumption_series_mmbtu_per_hour
Boiler | year_one_boiler_thermal_production_mmbtu | ExistingBoiler | annual_thermal_production_mmbtu
Boiler | year_one_boiler_thermal_production_series_mmbtu_per_hr | ExistingBoiler | thermal_production_series_mmbtu_per_hour
Boiler | year_one_thermal_to_load_series_mmbtu_per_hour | ExistingBoiler | thermal_to_load_series_mmbtu_per_hour
Boiler | year_one_thermal_to_steamturbine_series_mmbtu_per_hour | ExistingBoiler | thermal_to_steamturbine_series_mmbtu_per_hour
Boiler | year_one_thermal_to_tes_series_mmbtu_per_hour | ExistingBoiler | thermal_to_storage_series_mmbtu_per_hour
CHP | size_kw | CHP | size_kw
CHP | size_supplementary_firing_kw | CHP | size_supplemental_firing_kw
CHP | year_one_electric_energy_produced_kwh | CHP | annual_electric_production_kwh
CHP | year_one_electric_production_series_kw | CHP | electric_production_series_kw
CHP | year_one_fuel_used_mmbtu | CHP | annual_fuel_consumption_mmbtu
CHP | year_one_thermal_energy_produced_mmbtu | CHP | annual_thermal_production_mmbtu
CHP | year_one_thermal_to_load_series_mmbtu_per_hour | CHP | thermal_to_load_series_mmbtu_per_hour
CHP | year_one_thermal_to_steamturbine_series_mmbtu_per_hour | CHP | thermal_to_steamturbine_series_mmbtu_per_hour
CHP | year_one_thermal_to_tes_series_mmbtu_per_hour | CHP | thermal_to_storage_series_mmbtu_per_hour
CHP | year_one_thermal_to_waste_series_mmbtu_per_hour | CHP | thermal_curtailed_series_mmbtu_per_hour
CHP | year_one_to_battery_series_kw | CHP | electric_to_storage_series_kw
CHP | year_one_to_grid_series_kw | CHP | electric_to_grid_series_kw
CHP | year_one_to_load_series_kw | CHP | electric_to_load_series_kw
--- | (Added in v3) | CHP | thermal_production_series_mmbtu_per_hour
ColdTES | size_gal | ColdThermalStorage | size_gal
ColdTES | year_one_cold_tes_soc_series_pct | ColdThermalStorage | soc_series_fraction
ColdTES | year_one_thermal_from_cold_tes_series_ton | ColdThermalStorage | storage_to_load_series_ton
LoadProfileChillerThermal | year_one_chiller_thermal_load_series_ton | CoolingLoad | load_series_ton
  |   | CoolingLoad | annual_calculated_tonhour
LoadProfileChillerThermal | year_one_chiller_electric_load_series_kw | CoolingLoad | electric_chiller_base_load_series_kw
LoadProfileChillerThermal | annual_calculated_kwh_bau | CoolingLoad | annual_electric_chiller_base_load_kwh
LoadProfileChillerThermal | year_one_chiller_electric_load_series_kw_bau | CoolingLoad | electric_chiller_base_load_series_kw
ElectricChiller | year_one_electric_chiller_electric_consumption_kwh | ExistingChiller | annual_electric_consumption_kwh
ElectricChiller | year_one_electric_chiller_electric_consumption_series_kw | ExistingChiller | electric_consumption_series_kw
ElectricChiller | year_one_electric_chiller_thermal_production_tonhr | ExistingChiller | annual_thermal_production_tonhour
ElectricChiller | year_one_electric_chiller_thermal_to_load_series_ton | ExistingChiller | thermal_to_load_series_ton
ElectricChiller | year_one_electric_chiller_thermal_to_tes_series_ton | ExistingChiller | thermal_to_storage_series_ton
ElectricTariff | emissions_region | ElectricUtility | emissions_region
ElectricTariff | lifecycle_emissions_tCO2 | ElectricUtility | lifecycle_emissions_tonnes_CO2
ElectricTariff | lifecycle_emissions_tCO2_bau | ElectricUtility | lifecycle_emissions_tonnes_CO2_bau
ElectricTariff | lifecycle_emissions_tNOx | ElectricUtility | lifecycle_emissions_tonnes_NOx
ElectricTariff | lifecycle_emissions_tNOx_bau | ElectricUtility | lifecycle_emissions_tonnes_Nox_bau
ElectricTariff | lifecycle_emissions_tPM25 | ElectricUtility | lifecycle_emissions_tonnes_PM25
ElectricTariff | lifecycle_emissions_tPM25_bau | ElectricUtility | lifecycle_emissions_tonnes_PM25_bau
ElectricTariff | lifecycle_emissions_tSO2 | ElectricUtility | lifecycle_emissions_tonnes_SO2
ElectricTariff | lifecycle_emissions_tSO2_bau | ElectricUtility | lifecycle_emissions_tonnes_SO2_bau
ElectricTariff | total_chp_standby_cost_us_dollars | CHP | lifecycle_standby_cost_after_tax
ElectricTariff | total_coincident_peak_cost_bau_us_dollars | ElectricTariff | lifecycle_coincident_peak_cost_after_tax_bau
ElectricTariff | total_coincident_peak_cost_us_dollars | ElectricTariff | lifecycle_coincident_peak_cost_after_tax
ElectricTariff | total_demand_cost_bau_us_dollars | ElectricTariff | lifecycle_demand_cost_after_tax_bau
ElectricTariff | total_demand_cost_us_dollars | ElectricTariff | lifecycle_demand_cost_after_tax
ElectricTariff | total_energy_cost_bau_us_dollars | ElectricTariff | lifecycle_energy_cost_after_tax_bau
ElectricTariff | total_energy_cost_us_dollars | ElectricTariff | lifecycle_energy_cost_after_tax
ElectricTariff | total_export_benefit_bau_us_dollars | ElectricTariff | lifecycle_export_benefit_after_tax_bau
ElectricTariff | total_export_benefit_us_dollars | ElectricTariff | lifecycle_export_benefit_after_tax
ElectricTariff | total_fixed_cost_bau_us_dollars | ElectricTariff | lifecycle_fixed_cost_after_tax_bau
ElectricTariff | total_fixed_cost_us_dollars | ElectricTariff | lifecycle_fixed_cost_after_tax
ElectricTariff | total_min_charge_adder_bau_us_dollars | ElectricTariff | lifecycle_min_charge_adder_after_tax_bau
ElectricTariff | total_min_charge_adder_us_dollars | ElectricTariff | lifecycle_min_charge_adder_after_tax
ElectricTariff | year_one_bill_bau_us_dollars | ElectricTariff | year_one_bill_before_tax_bau
ElectricTariff | year_one_bill_us_dollars | ElectricTariff | year_one_bill_before_tax
ElectricTariff | year_one_chp_standby_cost_us_dollars | CHP | year_one_standby_cost_before_tax
ElectricTariff | year_one_coincident_peak_cost_bau_us_dollars | ElectricTariff | year_one_coincident_peak_cost_before_tax_bau
ElectricTariff | year_one_coincident_peak_cost_us_dollars | ElectricTariff | year_one_coincident_peak_cost_before_tax
ElectricTariff | year_one_demand_cost_bau_us_dollars | ElectricTariff | year_one_demand_cost_before_tax_bau
ElectricTariff | year_one_demand_cost_series_us_dollars_per_kw | ElectricTariff (Not yet   in v3)
ElectricTariff | year_one_demand_cost_us_dollars | ElectricTariff | year_one_demand_cost_before_tax
ElectricTariff | year_one_emissions_tCO2 | ElectricUtility | annual_emissions_tonnes_CO2
ElectricTariff | year_one_emissions_tCO2_bau | ElectricUtility | annual_emissions_tonnes_CO2_bau
ElectricTariff | year_one_emissions_tNOx | ElectricUtility | annual_emissions_tonnes_NOx
ElectricTariff | year_one_emissions_tNOx_bau | ElectricUtility | annual_emissions_tonnes_NOx_bau
ElectricTariff | year_one_emissions_tPM25 | ElectricUtility | annual_emissions_tonnes_PM25
ElectricTariff | year_one_emissions_tPM25_bau | ElectricUtility | annual_emissions_tonnes_PM25_bau
ElectricTariff | year_one_emissions_tSO2 | ElectricUtility | annual_emissions_tonnes_SO2
ElectricTariff | year_one_emissions_tSO2_bau | ElectricUtility | annual_emissions_tonnes_SO2_bau
ElectricTariff | year_one_energy_cost_bau_us_dollars | ElectricTariff | year_one_energy_cost_before_tax_bau
ElectricTariff | year_one_energy_cost_series_us_dollars_per_kwh | ElectricTariff (Not yet   in v3)
ElectricTariff | year_one_energy_cost_us_dollars | ElectricTariff | year_one_energy_cost_before_tax
ElectricTariff | year_one_energy_supplied_kwh | ElectricUtility | annual_energy_supplied_kwh
ElectricTariff | year_one_energy_supplied_kwh_bau | ElectricUtility | annual_energy_supplied_kwh_bau
ElectricTariff | year_one_export_benefit_bau_us_dollars | ElectricTariff | year_one_export_benefit_before_tax_bau
ElectricTariff | year_one_export_benefit_us_dollars | ElectricTariff | year_one_export_benefit_before_tax
ElectricTariff | year_one_fixed_cost_bau_us_dollars | ElectricTariff | year_one_fixed_cost_before_tax_bau
ElectricTariff | year_one_fixed_cost_us_dollars | ElectricTariff | year_one_fixed_cost_before_tax
ElectricTariff | year_one_min_charge_adder_bau_us_dollars | ElectricTariff | year_one_min_charge_adder_before_tax_bau
ElectricTariff | year_one_min_charge_adder_us_dollars | ElectricTariff | year_one_min_charge_adder_before_tax
ElectricTariff | year_one_to_battery_series_kw | ElectricUtility | electric_to_storage_series_kw
ElectricTariff | year_one_to_load_series_bau_kw | ElectricUtility | electric_to_load_series_kw_bau
ElectricTariff | year_one_to_load_series_kw | ElectricUtility | electric_to_load_series_kw
--- | (Added in v3) | ElectricUtility | distance_to_emissions_region_meters
Financial | additional_cap_costs_us_dollars | Financial | lifecycle_offgrid_other_capital_costs
Financial | annualized_payment_to_third_party_us_dollars | Financial | annualized_payment_to_third_party
Financial | developer_annual_free_cashflow_series_bau_us_dollars | Financial | developer_annual_free_cashflows
Financial | developer_om_and_replacement_present_cost_after_tax_us_dollars | Financial | developer_om_and_replacement_present_cost_after_tax
Financial | initial_capital_costs | Financial | initial_capital_costs
Financial | initial_capital_costs_after_incentives | Financial | initial_capital_costs_after_incentives
Financial | irr_pct | Financial | internal_rate_of_return
Financial | lcc_bau_us_dollars | Financial | lcc_bau
Financial | lcc_us_dollars | Financial | lcc
Financial | lcoe_component_diesel_capex_us_dollars_per_kwh | Financial |  
Financial | lcoe_component_fuel_us_dollars_per_kwh | Financial |  
Financial | lcoe_component_om_us_dollars_per_kwh | Financial |  
Financial | lcoe_component_other_annual_costs_us_dollars_per_kwh | Financial |  
Financial | lcoe_component_other_capex_us_dollars_per_kwh | Financial |  
Financial | lcoe_component_re_capex_us_dollars_per_kwh | Financial |  
Financial | microgrid_lcoe_us_dollars_per_kwh | Financial | offgrid_microgrid_lcoe_dollars_per_kwh
Financial | microgrid_upgrade_cost_us_dollars | Financial | lifecycle_MG_upgrade_and_fuel_cost
Financial | net_capital_costs | Financial | lifecycle_capital_costs
Financial | net_capital_costs_plus_om_us_dollars | Financial | lifecycle_capital_costs_plus_om_after_tax
Financial | net_om_us_dollars_bau | Financial |  
--- | (Added in v3) | Financial | lifecycle_om_costs_after_tax
Financial | net_present_cost_us_dollars | Financial | net_present_cost
Financial | npv_us_dollars | Financial | npv
Financial | offtaker_annual_free_cashflow_series_bau_us_dollars | Financial | offtaker_annual_free_cashflows_bau
Financial | offtaker_annual_free_cashflow_series_us_dollars | Financial | offtaker_annual_free_cashflows
Financial | offtaker_discounted_annual_free_cashflow_series_bau_us_dollars | Financial | offtaker_discounted_annual_free_cashflows_bau
Financial | offtaker_discounted_annual_free_cashflow_series_us_dollars | Financial | offtaker_discounted_annual_free_cashflows
Financial | om_and_replacement_present_cost_after_tax_us_dollars | Financial | om_and_replacement_present_cost_after_tax
Financial | replacement_costs | Financial | replacements_future_cost_after_tax
--- | (Added in v3) | Financial | replacements_present_cost_after_tax
Financial | simple_payback_years | Financial | simple_payback_years
Financial | total_annual_cost_us_dollars | Financial | lifecycle_offgrid_other_annual_costs_after_tax
Financial | total_om_costs_bau_us_dollars | Financial | lifecycle_om_costs_after_tax_bau
Financial | total_om_costs_us_dollars | Financial | lifecycle_om_costs_after_tax
--- | (Added in v3) | Financial | lifecycle_om_costs_before_tax_bau
--- | (Added in v3) | Financial | lifecycle_om_costs_before_tax
Financial | total_production_incentive_after_tax | Financial | lifecycle_production_incentive_after_tax
Financial | year_one_om_costs_before_tax_bau_us_dollars | Financial | year_one_om_costs_before_tax_bau
Financial | year_one_om_costs_before_tax_us_dollars | Financial | year_one_om_costs_before_tax
Financial | year_one_om_costs_us_dollars | Financial | year_one_om_costs_after_tax
--- | (Added in v3) | Financial | lifecycle_generation_tech_capital_costs
--- | (Added in v3) | Financial | lifecycle_storage_capital_costs
FuelTariff | total_fuel_cost_us_dollars | Financial | lifecycle_fuel_costs_after_tax
--- | (Added in v3) | Financial | lifecycle_chp_standby_cost_after_tax
--- | (Added in v3) | Financial | lifecycle_elecbill_after_tax
--- | (Added in v3) | Financial | lifecycle_outage_cost
Site | lifecycle_emissions_cost_CO2 | Financial | lifecycle_emissions_cost_climate
Site | lifecycle_emissions_cost_CO2_bau | Financial | lifecycle_emissions_cost_climate_bau
Site | breakeven_cost_of_emissions_reduction_us_dollars_per_tCO2 | Financial | breakeven_cost_of_emissions_reduction_per_tonne_CO2
Site | lifecycle_emissions_cost_Health | Financial | lifecycle_emissions_cost_health
Site | lifecycle_emissions_cost_Health_bau | Financial | lifecycle_emissions_cost_health_bau
--- | (Added in v3) | FlexibleHVAC | purchased
--- | (Added in v3) | FlexibleHVAC | temperatures_degC_node_by_time
--- | (Added in v3) | FlexibleHVAC | upgrade_cost
FuelTariff | total_boiler_fuel_cost_bau_us_dollars | ExistingBoiler | lifecycle_fuel_cost_after_tax_bau
FuelTariff | total_boiler_fuel_cost_us_dollars | ExistingBoiler | lifecycle_fuel_cost_after_tax
FuelTariff | total_chp_fuel_cost_us_dollars | CHP | lifecycle_fuel_cost_after_tax
FuelTariff | total_newboiler_fuel_cost_us_dollars | Boiler | lifecycle_fuel_cost_after_tax
FuelTariff | year_one_boiler_fuel_cost_bau_us_dollars |   |  
FuelTariff | year_one_boiler_fuel_cost_us_dollars | ExistingBoiler | year_one_fuel_cost_before_tax
FuelTariff | year_one_chp_fuel_cost_us_dollars | CHP | year_one_fuel_cost_before_tax
FuelTariff | year_one_newboiler_fuel_cost_us_dollars | Boiler | year_one_fuel_cost_before_tax
Generator | average_yearly_energy_exported_kwh | --- | (Removed in v3)
Generator | average_yearly_energy_produced_kwh | Generator | annual_energy_produced_kwh
Generator | existing_gen_total_fixed_om_cost_us_dollars | Generator | lifecycle_fixed_om_cost_bau
Generator | existing_gen_total_fuel_cost_us_dollars | Generator | lifecycle_fuel_cost_after_tax_bau
Generator | existing_gen_total_variable_om_cost_us_dollars | Generator | lifecycle_variable_om_cost_after_tax_bau
Generator | existing_gen_year_one_fuel_cost_us_dollars | Generator | year_one_fuel_cost_before_tax_bau
Generator | existing_gen_year_one_variable_om_cost_us_dollars | Generator | year_one_variable_om_cost_before_tax_bau
Generator | fuel_used_gal | Generator | annual_fuel_consumption_gal
Generator | fuel_used_gal_bau | Generator | fuel_used_gal_bau
Generator | fuel_used_series_gal | Generator |  
Generator | size_kw | Generator | size_kw
Generator | sr_provided_series_kw | Generator |  
Generator | total_fixed_om_cost_us_dollars | Generator | lifecycle_fixed_om_cost_after_tax
Generator | total_fuel_cost_us_dollars | Generator | lifecycle_fuel_cost_after_tax
Generator | total_variable_om_cost_us_dollars | Generator | lifecycle_variable_om_cost_after_tax
Generator | year_one_energy_produced_kwh | Generator | year_one_energy_produced_kwh
Generator | year_one_fixed_om_cost_us_dollars | Generator | year_one_fixed_om_cost_before_tax
--- | (Added in v3) | Generator | year_one_fixed_om_cost_before_tax_bau
Generator | year_one_fuel_cost_us_dollars | Generator | year_one_fuel_cost_before_tax
Generator | year_one_power_production_series_kw | Generator |  
Generator | year_one_to_battery_series_kw | Generator | electric_to_storage_series_kw
Generator | year_one_to_grid_series_kw | Generator | electric_to_grid_series_kw
Generator | year_one_to_load_series_kw | Generator | electric_to_load_series_kw
Generator | year_one_variable_om_cost_us_dollars | Generator | year_one_variable_om_cost_before_tax
GHP | cooling_thermal_reduction_series_ton |   |  
GHP | ghp_chosen_uuid |   |  
GHP | ghpghx_chosen_outputs |   |  
GHP | size_heat_pump_ton |   |  
GHP | space_heating_thermal_reduction_series_mmbtu_per_hr |   |  
--- | (Added in v3) | GHP (Not yet in v3) | ghp_option_chosen
--- | (Added in v3) | GHP (Not yet in v3) | heating_thermal_load_reduction_with_ghp_kw
--- | (Added in v3) | GHP (Not yet in v3) | cooling_thermal_load_reduction_with_ghp_kw
--- | (Added in v3) | HeatingLoad | dhw_thermal_load_series_mmbtu_per_hour
--- | (Added in v3) | HeatingLoad | space_heating_thermal_load_series_mmbtu_per_hour
--- | (Added in v3) | HeatingLoad | total_heating_thermal_load_series_mmbtu_per_hour
--- | (Added in v3) | HeatingLoad | annual_calculated_dhw_thermal_load_mmbtu
--- | (Added in v3) | HeatingLoad | annual_calculated_space_heating_thermal_load_mmbtu
--- | (Added in v3) | HeatingLoad | annual_calculated_total_heating_thermal_load_mmbtu
HotTES | size_gal | HotThermalStorage | size_gal
HotTES | year_one_hot_tes_soc_series_pct | HotThermalStorage | soc_series_fraction
HotTES | year_one_thermal_from_hot_tes_series_mmbtu_per_hr | HotThermalStorage | storage_to_load_series_mmbtu_per_hour
LoadProfile | annual_calculated_kwh | ElectricLoad | annual_calculated_kwh
LoadProfile | bau_sustained_time_steps | --- | (Removed in v3)
LoadProfile | critical_load_series_kw | ElectricLoad | critical_load_series_kw
LoadProfile | load_met_pct | ElectricLoad | offgrid_load_met_fraction
LoadProfile | load_met_series_kw | ElectricLoad | offgrid_load_met_series_kw
LoadProfile | resilience_check_flag | --- | (Removed in v3)
LoadProfile | sr_required_series_kw | --- | (Removed in v3)
LoadProfile | sustain_hours | --- | (Removed in v3)
LoadProfile | total_sr_provided | --- | (Removed in v3)
LoadProfile | total_sr_required | ElectricLoad | offgrid_annual_oper_res_required_series_kwh
LoadProfile | year_one_electric_load_series_kw | ElectricLoad | load_series_kw
LoadProfileBoilerFuel | annual_calculated_boiler_fuel_load_mmbtu_bau |   |  
LoadProfileBoilerFuel | year_one_boiler_fuel_load_series_mmbtu_per_hr |   |  
LoadProfileBoilerFuel | year_one_boiler_thermal_load_series_mmbtu_per_hr |   |  
NewBoiler | size_mmbtu_per_hr | Boiler | size_mmbtu_per_hour
NewBoiler | year_one_boiler_fuel_consumption_mmbtu | Boiler | annual_fuel_consumption_mmbtu
NewBoiler | year_one_boiler_fuel_consumption_series_mmbtu_per_hr | Boiler | fuel_consumption_series_mmbtu_per_hour
NewBoiler | year_one_boiler_thermal_production_mmbtu | Boiler | annual_thermal_production_mmbtu
NewBoiler | year_one_boiler_thermal_production_series_mmbtu_per_hr | Boiler | thermal_production_series_mmbtu_per_hour
NewBoiler | year_one_thermal_to_load_series_mmbtu_per_hour | Boiler | thermal_to_load_series_mmbtu_per_hour
NewBoiler | year_one_thermal_to_steamturbine_series_mmbtu_per_hour | Boiler | thermal_to_steamturbine_series_mmbtu_per_hour
NewBoiler | year_one_thermal_to_tes_series_mmbtu_per_hour | Boiler | thermal_to_storage_series_mmbtu_per_hour
--- | (Added in v3) | Boiler | lifecycle_per_unit_prod_om_costs
--- | (Added in v3) | Outages | expected_outage_cost
--- | (Added in v3) | Outages | max_outage_cost_per_outage_duration_series
--- | (Added in v3) | Outages | unserved_load_series
--- | (Added in v3) | Outages | unserved_load_per_outage_series
--- | (Added in v3) | Outages | mg_storage_upgrade_cost
--- | (Added in v3) | Outages | storage_upgraded
--- | (Added in v3) | Outages | discharge_from_storage_series
--- | (Added in v3) | Outages | PVmg_kw
--- | (Added in v3) | Outages | mg_PV_upgrade_cost
--- | (Added in v3) | Outages | mgPV_to_storage_series
--- | (Added in v3) | Outages | mgPV_curtailed_series
--- | (Added in v3) | Outages | mgPV_to_load_series
--- | (Added in v3) | Outages | Generatormg_kw
--- | (Added in v3) | Outages | mg_Generator_upgrade_cost
--- | (Added in v3) | Outages | mgGenerator_to_storage_series
--- | (Added in v3) | Outages | mgGenerator_curtailed_series
--- | (Added in v3) | Outages | mgGenerator_to_load_series
--- | (Added in v3) | Outages | mg_Generator_fuel_used
Profile | parse_run_outputs_seconds |   |  
Profile | pre_setup_scenario_seconds |   |  
Profile | reopt_bau_seconds |   |  
Profile | reopt_seconds |   |  
Profile | setup_scenario_seconds |   |  
PV | average_yearly_energy_exported_kwh | PV | annual_energy_exported_kwh
PV | average_yearly_energy_produced_bau_kwh | PV | annual_energy_produced_kwh_bau
PV | average_yearly_energy_produced_kwh | PV | annual_energy_produced_kwh
PV | existing_pv_om_cost_us_dollars | PV | lifecycle_om_cost_after_tax_bau
PV | pv_name | PV | name
PV | size_kw | PV | size_kw
PV | sr_provided_series_kw | PV |  
PV | sr_required_series_kw | PV |  
PV | station_distance_km | PV |  
PV | station_latitude | PV |  
PV | station_longitude | PV |  
PV | year_one_curtailed_production_series_kw | PV | electric_curtailed_series_kw
PV | year_one_energy_produced_bau_kwh | PV | year_one_energy_produced_kwh_bau
PV | year_one_energy_produced_kwh | PV | year_one_energy_produced_kwh
PV | year_one_power_production_series_kw | PV |  
PV | year_one_to_battery_series_kw | PV | electric_to_storage_series_kw
PV | year_one_to_grid_series_kw | PV | electric_to_grid_series_kw
PV | year_one_to_load_series_kw | PV | electric_to_load_series_kw
--- | (Added in v3) | PV | lifecycle_om_cost_after_tax
Scenario | api_version |   |  
Scenario | lower_bound |   |  
Scenario | optimality_gap |   |  
Scenario | run_uuid |   |  
Scenario | status |   |  
Site | annual_renewable_electricity_kwh | Site | annual_renewable_electricity_kwh
Site | annual_renewable_electricity_kwh_bau | Site | annual_renewable_electricity_kwh_bau
Site | annual_renewable_electricity_pct | Site | renewable_electricity_fraction
Site | annual_renewable_electricity_pct_bau | Site | renewable_electricity_fraction_bau
Site | annual_total_renewable_energy_pct | Site | total_renewable_energy_fraction
Site | annual_total_renewable_energy_pct_bau | Site | total_renewable_energy_fraction_bau
Site | lifecycle_emissions_from_fuelburn_tCO2 | Site | lifecycle_emissions_from_fuelburn_tonnes_CO2
Site | lifecycle_emissions_from_fuelburn_tCO2_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_CO2_bau
Site | lifecycle_emissions_from_fuelburn_tNOx | Site | lifecycle_emissions_from_fuelburn_tonnes_NOx
Site | lifecycle_emissions_from_fuelburn_tNOx_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_NOx_bau
Site | lifecycle_emissions_from_fuelburn_tPM25 | Site | lifecycle_emissions_from_fuelburn_tonnes_PM25
Site | lifecycle_emissions_from_fuelburn_tPM25_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_PM25_bau
Site | lifecycle_emissions_from_fuelburn_tSO2 | Site | lifecycle_emissions_from_fuelburn_tonnes_SO2
Site | lifecycle_emissions_from_fuelburn_tSO2_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_SO2_bau
Site | lifecycle_emissions_reduction_CO2_pct | Site | lifecycle_emissions_reduction_CO2_fraction
Site | lifecycle_emissions_tCO2 | Site | lifecycle_emissions_tonnes_CO2
Site | lifecycle_emissions_tCO2_bau | Site | lifecycle_emissions_tonnes_CO2_bau
Site | lifecycle_emissions_tNOx | Site | lifecycle_emissions_tonnes_NOx
Site | lifecycle_emissions_tNOx_bau | Site | lifecycle_emissions_tonnes_NOx_bau
Site | lifecycle_emissions_tPM25 | Site | lifecycle_emissions_tonnes_PM25
Site | lifecycle_emissions_tPM25_bau | Site | lifecycle_emissions_tonnes_PM25_bau
Site | lifecycle_emissions_tSO2 | Site | lifecycle_emissions_tonnes_SO2
Site | lifecycle_emissions_tSO2_bau | Site | lifecycle_emissions_tonnes_SO2_bau
Site | year_one_emissions_from_fuelburn_tCO2 | Site | annual_emissions_from_fuelburn_tonnes_CO2
Site | year_one_emissions_from_fuelburn_tCO2_bau | Site | annual_emissions_from_fuelburn_tonnes_CO2_bau
Site | year_one_emissions_from_fuelburn_tNOx | Site | annual_emissions_from_fuelburn_tonnes_NOx
Site | year_one_emissions_from_fuelburn_tNOx_bau | Site | annual_emissions_from_fuelburn_tonnes_NOx_bau
Site | year_one_emissions_from_fuelburn_tPM25 | Site | annual_emissions_from_fuelburn_tonnes_PM25
Site | year_one_emissions_from_fuelburn_tPM25_bau | Site | annual_emissions_from_fuelburn_tonnes_PM25_bau
Site | year_one_emissions_from_fuelburn_tSO2 | Site | annual_emissions_from_fuelburn_tonnes_SO2
Site | year_one_emissions_from_fuelburn_tSO2_bau | Site | annual_emissions_from_fuelburn_tonnes_SO2_bau
Site | year_one_emissions_tCO2 | Site | annual_emissions_tonnes_CO2
Site | year_one_emissions_tCO2_bau | Site | annual_emissions_tonnes_CO2_bau
Site | year_one_emissions_tNOx | Site | annual_emissions_tonnes_NOx
Site | year_one_emissions_tNOx_bau | Site | annual_emissions_tonnes_NOx_bau
Site | year_one_emissions_tPM25 | Site | annual_emissions_tonnes_PM25
Site | year_one_emissions_tPM25_bau | Site | annual_emissions_tonnes_PM25_bau
Site | year_one_emissions_tSO2 | Site | annual_emissions_tonnes_SO2
Site | year_one_emissions_tSO2_bau | Site | annual_emissions_tonnes_SO2_bau
SteamTurbine | size_kw | SteamTurbine | size_kw
SteamTurbine | year_one_electric_energy_produced_kwh | SteamTurbine | annual_electric_production_kwh
SteamTurbine | year_one_electric_production_series_kw | SteamTurbine | electric_production_series_kw
SteamTurbine | year_one_thermal_consumption_mmbtu | SteamTurbine | annual_thermal_consumption_mmbtu
SteamTurbine | year_one_thermal_consumption_series_mmbtu_per_hr | SteamTurbine | thermal_consumption_series_mmbtu_per_hour
SteamTurbine | year_one_thermal_energy_produced_mmbtu | SteamTurbine | annual_thermal_production_mmbtu
SteamTurbine | year_one_thermal_to_load_series_mmbtu_per_hour | SteamTurbine | thermal_to_load_series_mmbtu_per_hour
SteamTurbine | year_one_thermal_to_tes_series_mmbtu_per_hour | SteamTurbine | thermal_to_storage_series_mmbtu_per_hour
SteamTurbine | year_one_to_battery_series_kw | SteamTurbine | electric_to_storage_series_kw
SteamTurbine | year_one_to_grid_series_kw | SteamTurbine | electric_to_grid_series_kw
SteamTurbine | year_one_to_load_series_kw | SteamTurbine | electric_to_load_series_kw
Storage | size_kw | ElectricStorage | size_kw
Storage | size_kwh | ElectricStorage | size_kwh
Storage | sr_provided_series_kw | ElectricStorage |  
Storage | year_one_soc_series_pct | ElectricStorage | soc_series_fraction
Storage | year_one_to_grid_series_kw | ElectricStorage |  
Storage | year_one_to_load_series_kw | ElectricStorage | storage_to_load_series_kw
--- | (Added in v3) | ElectricStorage | initial_capital_cost
--- | (Added in v3) | ElectricStorage | state_of_health
--- | (Added in v3) | ElectricStorage | maintenance_cost
--- | (Added in v3) | ElectricStorage | replacement_month
Wind | average_yearly_energy_exported_kwh | Wind | annual_energy_exported_kwh
Wind | average_yearly_energy_produced_kwh | Wind | annual_energy_produced_kwh
Wind | size_kw | Wind | size_kw
Wind | year_one_curtailed_production_series_kw | Wind | electric_curtailed_series_kw
Wind | year_one_energy_produced_kwh | --- | (Removed in v3)
Wind | year_one_power_production_series_kw |   |  
Wind | year_one_to_battery_series_kw | Wind | electric_to_storage_series_kw
Wind | year_one_to_grid_series_kw | Wind | electric_to_grid_series_kw
Wind | year_one_to_load_series_kw | Wind | electric_to_load_series_kw
--- | (Added in v3) | Wind | lifecycle_om_cost_after_tax
--- | (Added in v3) | Wind | year_one_om_cost_before_tax
--- | (Added in v3) | Wind | lcoe_per_kwh

