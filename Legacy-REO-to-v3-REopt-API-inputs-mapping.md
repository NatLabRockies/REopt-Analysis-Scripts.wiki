This page explains how REopt inputs have changed from legacy REO API to new v3 REopt API. The inputs section details how the inputs processing has changed between legacy REO and v3 REopt API. Users who want to use v3 REopt API will have to set up their input JSON scenarios per the "JOB field parent" and "JOB field name" columns. For example `LoadProfileBoilerFuel` -> `doe_reference_name` field in REO app has moved to `SpaceHeatingLoad` key in the JOB app.

# Inputs
| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
AbsorptionChiller | chiller_cop |  |  | 
AbsorptionChiller | chiller_elec_cop |  |  | 
AbsorptionChiller | installed_cost_us_dollars_per_ton |  |  | 
AbsorptionChiller | macrs_bonus_pct |  |  | 
AbsorptionChiller | macrs_option_years |  |  | 
AbsorptionChiller | max_ton |  |  | 
AbsorptionChiller | min_ton |  |  | 
AbsorptionChiller | om_cost_us_dollars_per_ton |  |  | 
Boiler | boiler_efficiency | ExistingBoiler | efficiency |
Boiler | can_supply_steam_turbine |  |  | 
Boiler | emissions_factor_lb_CO2_per_mmbtu | ExistingBoiler | emissions_factor_lb_CO2_per_mmbtu | 
Boiler | emissions_factor_lb_NOx_per_mmbtu | ExistingBoiler | emissions_factor_lb_NOx_per_mmbtu | 
Boiler | emissions_factor_lb_PM25_per_mmbtu | ExistingBoiler | emissions_factor_lb_PM25_per_mmbtu | 
Boiler | emissions_factor_lb_SO2_per_mmbtu | ExistingBoiler | emissions_factor_lb_SO2_per_mmbtu | 
Boiler | existing_boiler_production_type_steam_or_hw | ExistingBoiler | production_type | 
Boiler | max_thermal_factor_on_peak_load | ExistingBoiler | max_thermal_factor_on_peak_load | 
CHP | can_curtail | CHP | can_curtail | 
CHP | can_export_beyond_site_load | CHP |  | 
CHP | can_export_beyond_site_load | CHP | can_export_beyond_nem_limit |
CHP | can_net_meter | CHP | can_net_meter | 
CHP | can_supply_steam_turbine | CHP | can_supply_steam_turbine | 
CHP | can_wholesale | CHP | can_wholesale | 
CHP | chp_unavailability_periods | CHP | unavailability_periods | 
CHP | cooling_thermal_factor | CHP | cooling_thermal_factor |  
CHP | elec_effic_full_load | CHP | electric_efficiency_full_load | 
CHP | elec_effic_half_load | CHP | electric_efficiency_half_load  | 
CHP | emissions_factor_lb_CO2_per_mmbtu | CHP | emissions_factor_lb_CO2_per_mmbtu | 
CHP | emissions_factor_lb_NOx_per_mmbtu | CHP | emissions_factor_lb_NOx_per_mmbtu | 
CHP | emissions_factor_lb_PM25_per_mmbtu | CHP | emissions_factor_lb_PM25_per_mmbtu | 
CHP | emissions_factor_lb_SO2_per_mmbtu | CHP | emissions_factor_lb_SO2_per_mmbtu | 
CHP | federal_itc_pct | CHP | federal_itc_fraction | 
CHP | federal_rebate_us_dollars_per_kw | CHP | federal_rebate_per_kw | 
CHP | installed_cost_us_dollars_per_kw | CHP | installed_cost_per_kw | 
CHP | macrs_bonus_pct | CHP | macrs_bonus_fraction | 
CHP | macrs_itc_reduction | CHP | macrs_itc_reduction | 
CHP | macrs_option_years | CHP | macrs_option_years |  
CHP | max_kw | CHP | max_kw | 
CHP | min_allowable_kw | CHP | min_allowable_kw | 
CHP | min_kw | CHP | min_kw | 
CHP | min_turn_down_pct | CHP | min_turn_down_fraction | 
CHP | om_cost_us_dollars_per_hr_per_kw_rated | CHP | om_cost_per_hr_per_kw_rated | 
CHP | om_cost_us_dollars_per_kw | CHP | om_cost_per_kw | 
CHP | om_cost_us_dollars_per_kwh | CHP | om_cost_per_kwh | 
CHP | pbi_max_us_dollars | CHP | production_incentive_max_benefit | 
CHP | pbi_system_max_kw | CHP | production_incentive_max_kw | 
CHP | pbi_us_dollars_per_kwh | CHP | production_incentive_per_kwh | 
CHP | pbi_years | CHP | production_incentive_years | 
CHP | prime_mover | CHP | prime_mover | 
CHP | size_class | CHP | size_class | 
CHP | state_ibi_max_us_dollars | CHP | state_ibi_max | 
CHP | state_ibi_pct | CHP | state_ibi_fraction | 
CHP | state_rebate_max_us_dollars | CHP | state_rebate_max | 
CHP | state_rebate_us_dollars_per_kw | CHP | state_rebate_per_kw | 
CHP | supplementary_firing_capital_cost_per_kw | CHP | supplementary_firing_capital_cost_per_kw | 
CHP | supplementary_firing_efficiency | CHP | supplementary_firing_efficiency | 
CHP | supplementary_firing_max_steam_ratio | CHP | supplementary_firing_max_steam_ratio | 
CHP | tech_size_for_cost_curve | CHP | tech_sizes_for_cost_curve | 
CHP | thermal_effic_full_load | CHP | thermal_efficiency_full_load | 
CHP | thermal_effic_half_load | CHP | thermal_efficiency_half_load | 
CHP | utility_ibi_max_us_dollars | CHP | utility_ibi_max | 
CHP | utility_ibi_pct | CHP | utility_ibi_fraction | 
CHP | utility_rebate_max_us_dollars | CHP | utility_rebate_max | 
CHP | utility_rebate_us_dollars_per_kw | CHP | utility_rebate_per_kw | 
ColdTES | chilled_supply_water_temp_degF |  |  | 
ColdTES | installed_cost_us_dollars_per_gal |  |  | 
ColdTES | internal_efficiency_pct |  |  | 
ColdTES | macrs_bonus_pct |  |  | 
ColdTES | macrs_option_years |  |  | 
ColdTES | max_gal |  |  | 
ColdTES | min_gal |  |  | 
ColdTES | om_cost_us_dollars_per_gal |  |  | 
ColdTES | soc_init_pct |  |  | 
ColdTES | soc_min_pct |  |  | 
ColdTES | thermal_decay_rate_fraction |  |  | 
ColdTES | warmed_return_water_temp_degF |  |  |
ElectricChiller | max_thermal_factor_on_peak_load |  |  |
ElectricTariff | add_blended_rates_to_urdb_rate | ElectricTariff | add_monthly_rates_to_urdb_rate | 
ElectricTariff | add_tou_energy_rates_to_urdb_rate | ElectricTariff | add_tou_energy_rates_to_urdb_rate | 
ElectricTariff | blended_annual_demand_charges_us_dollars_per_kw | ElectricTariff | blended_annual_demand_rate | 
ElectricTariff | blended_annual_rates_us_dollars_per_kwh | ElectricTariff | blended_annual_energy_rate | 
ElectricTariff | blended_monthly_demand_charges_us_dollars_per_kw | ElectricTariff | monthly_demand_rates | 
ElectricTariff | blended_monthly_rates_us_dollars_per_kwh | ElectricTariff | monthly_energy_rates | 
ElectricTariff | chp_does_not_reduce_demand_charges | CHP | reduces_demand_charges | 
ElectricTariff | chp_standby_rate_us_dollars_per_kw_per_month | CHP | standby_rate_per_kw_per_month | 
ElectricTariff | coincident_peak_load_active_timesteps | ElectricTariff | coincident_peak_load_active_time_steps | 
ElectricTariff | coincident_peak_load_charge_us_dollars_per_kw | ElectricTariff | coincident_peak_load_charge_per_kw | 
ElectricTariff | emissions_factor_CO2_pct_decrease | ElectricUtility | emissions_factor_CO2_decrease_pct | 
ElectricTariff | emissions_factor_NOx_pct_decrease | ElectricUtility | emissions_factor_NOx_decrease_pct | 
ElectricTariff | emissions_factor_PM25_pct_decrease | ElectricUtility | emissions_factor_PM25_decrease_pct | 
ElectricTariff | emissions_factor_series_lb_NOx_per_kwh | ElectricUtility | emissions_factor_series_lb_NOx_per_kwh | 
ElectricTariff | emissions_factor_series_lb_CO2_per_kwh | ElectricUtility | emissions_factor_series_lb_CO2_per_kwh | 
ElectricTariff | emissions_factor_series_lb_PM25_per_kwh | ElectricUtility | emissions_factor_series_lb_PM25_per_kwh | 
ElectricTariff | emissions_factor_series_lb_SO2_per_kwh | ElectricUtility | emissions_factor_series_lb_SO2_per_kwh | 
ElectricTariff | emissions_factor_SO2_pct_decrease | ElectricUtility | emissions_factor_SO2_decrease_pct | 
ElectricTariff | interconnection_limit_kw | ElectricUtility | interconnection_limit_kw | 
ElectricTariff | net_metering_limit_kw | ElectricUtility | net_metering_limit_kw | 
ElectricTariff | tou_energy_rates_us_dollars_per_kwh | ElectricTariff | tou_energy_rates_per_kwh | 
ElectricTariff | urdb_label | ElectricTariff | urdb_label | 
ElectricTariff | urdb_rate_name | ElectricTariff | urdb_rate_name | 
ElectricTariff | urdb_response | ElectricTariff | urdb_response | 
ElectricTariff | urdb_utility_name | ElectricTariff | urdb_utility_name | 
ElectricTariff | wholesale_rate_above_site_load_us_dollars_per_kwh |  |  | 
ElectricTariff | wholesale_rate_us_dollars_per_kwh |  |  | 
Financial | analysis_years |  |  | 
Financial | boiler_fuel_escalation_pct |  |  | 
Financial | chp_fuel_escalation_pct |  |  | 
Financial | co2_cost_escalation_pct |  |  | 
Financial | co2_cost_us_dollars_per_tonne |  |  | 
Financial | escalation_pct |  |  | 
Financial | generator_fuel_escalation_pct |  |  | 
Financial | microgrid_upgrade_cost_pct |  |  | 
Financial | newboiler_fuel_escalation_pct |  |  | 
Financial | nox_cost_escalation_pct |  |  | 
Financial | nox_cost_us_dollars_per_tonne_grid |  |  | 
Financial | nox_cost_us_dollars_per_tonne_onsite_fuelburn |  |  | 
Financial | offtaker_discount_pct |  |  | 
Financial | offtaker_tax_pct |  |  | 
Financial | om_cost_escalation_pct |  |  | 
Financial | other_annual_costs_us_dollars_per_year |  |  | 
Financial | other_capital_costs_us_dollars |  |  | 
Financial | owner_discount_pct |  |  | 
Financial | owner_tax_pct |  |  | 
Financial | pm25_cost_escalation_pct |  |  | 
Financial | pm25_cost_us_dollars_per_tonne_grid |  |  | 
Financial | pm25_cost_us_dollars_per_tonne_onsite_fuelburn |  |  | 
Financial | so2_cost_escalation_pct |  |  | 
Financial | so2_cost_us_dollars_per_tonne_grid |  |  | 
Financial | so2_cost_us_dollars_per_tonne_onsite_fuelburn |  |  | 
Financial | third_party_ownership |  |  | 
Financial | value_of_lost_load_us_dollars_per_kwh |  |  |
FuelTariff | boiler_fuel_blended_annual_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | boiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | boiler_fuel_percent_RE |  |  | 
FuelTariff | chp_fuel_blended_annual_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | chp_fuel_blended_monthly_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | chp_fuel_percent_RE | CHP | fuel_renewable_energy_fraction | 
FuelTariff | chp_fuel_type | CHP | fuel_type | 
FuelTariff | existing_boiler_fuel_type | ExistingBoiler | fuel_type | 
FuelTariff | newboiler_fuel_blended_annual_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | newboiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu |  |  | 
FuelTariff | newboiler_fuel_percent_RE |  |  | 
FuelTariff | newboiler_fuel_type |  |  |
Generator | can_curtail | Generator | can_curtail | 
Generator | can_export_beyond_site_load | Generator | can_export_beyond_nem_limit | 
Generator | can_net_meter | Generator | can_net_meter | 
Generator | can_wholesale | Generator | can_wholesale | 
Generator | diesel_fuel_cost_us_dollars_per_gallon | Generator | fuel_cost_per_gallon | 
Generator | emissions_factor_lb_CO2_per_gal | Generator | emissions_factor_lb_CO2_per_gal | 
Generator | emissions_factor_lb_NOx_per_gal | Generator | emissions_factor_lb_NOx_per_gal | 
Generator | emissions_factor_lb_PM25_per_gal | Generator | emissions_factor_lb_PM25_per_gal | 
Generator | emissions_factor_lb_SO2_per_gal | Generator | emissions_factor_lb_SO2_per_gal | 
Generator | existing_kw | Generator | existing_kw | 
Generator | federal_itc_pct | Generator | federal_itc_fraction | 
Generator | federal_rebate_us_dollars_per_kw | Generator | federal_rebate_per_kw | 
Generator | fuel_avail_gal | Generator | fuel_avail_gal | 
Generator | fuel_intercept_gal_per_hr | Generator | fuel_intercept_gal_per_hr | 
Generator | fuel_slope_gal_per_kwh | Generator | fuel_slope_gal_per_kwh | 
Generator | generator_fuel_percent_RE | Generator | fuel_renewable_energy_fraction | 
Generator | generator_only_runs_during_grid_outage | Generator | only_runs_during_grid_outage |
Generator | generator_sells_energy_back_to_grid |  |  |
|  |  | Generator | sells_energy_back_to_grid |  
Generator | installed_cost_us_dollars_per_kw | Generator | installed_cost_per_kw | 
Generator | macrs_bonus_pct | Generator | macrs_bonus_fraction | 
Generator | macrs_itc_reduction | Generator | macrs_itc_reduction | 
Generator | macrs_option_years | Generator | macrs_option_years | 
Generator | max_kw | Generator | max_kw | 
Generator | min_kw | Generator | min_kw | 
Generator | min_turn_down_pct | Generator | min_turn_down_fraction | 
Generator | om_cost_us_dollars_per_kw | Generator | om_cost_per_kw | 
Generator | om_cost_us_dollars_per_kwh | Generator | om_cost_per_kwh | 
Generator | pbi_max_us_dollars | Generator | production_incentive_max_benefit | 
Generator | pbi_system_max_kw | Generator | production_incentive_max_kw | 
Generator | pbi_us_dollars_per_kwh | Generator | production_incentive_per_kwh | 
Generator | pbi_years | Generator | production_incentive_years | 
Generator |  | Generator | replace_cost_per_kw |
Generator | state_ibi_max_us_dollars | Generator | state_ibi_max | 
Generator | state_ibi_pct | Generator | state_ibi_fraction | 
Generator | state_rebate_max_us_dollars | Generator | state_rebate_max | 
Generator | state_rebate_us_dollars_per_kw | Generator | state_rebate_per_kw | 
Generator | useful_life_years | Generator | replacement_year | 
Generator | utility_ibi_max_us_dollars | Generator | utility_ibi_max | 
Generator | utility_ibi_pct | Generator | utility_ibi_fraction | 
Generator | utility_rebate_max_us_dollars | Generator | utility_rebate_max | 
Generator | utility_rebate_us_dollars_per_kw | Generator | utility_rebate_per_kw | 
GHP | building_sqft |  |  | 
GHP | can_serve_dhw |  |  | 
GHP | cooling_efficiency_thermal_factor |  |  | 
GHP | federal_itc_pct |  |  | 
GHP | federal_rebate_us_dollars_per_ton |  |  | 
GHP | ghpghx_inputs |  |  | 
GHP | ghpghx_response_uuids |  |  | 
GHP | ghpghx_responses |  |  | 
GHP | heatpump_capacity_sizing_factor_on_peak_load |  |  | 
GHP | installed_cost_building_hydronic_loop_us_dollars_per_sqft |  |  | 
GHP | installed_cost_ghx_us_dollars_per_ft |  |  | 
GHP | installed_cost_heatpump_us_dollars_per_ton |  |  | 
GHP | macrs_bonus_pct |  |  | 
GHP | macrs_itc_reduction |  |  | 
GHP | macrs_option_years |  |  | 
GHP | om_cost_us_dollars_per_sqft_year |  |  | 
GHP | require_ghp_purchase |  |  | 
GHP | space_heating_efficiency_thermal_factor |  |  | 
GHP | state_ibi_max_us_dollars |  |  | 
GHP | state_ibi_pct |  |  | 
GHP | state_rebate_max_us_dollars |  |  | 
GHP | state_rebate_us_dollars_per_ton |  |  | 
GHP | utility_ibi_max_us_dollars |  |  | 
GHP | utility_ibi_pct |  |  | 
GHP | utility_rebate_max_us_dollars |  |  | 
GHP | utility_rebate_us_dollars_per_ton |  |  |
HotTES | cooled_return_water_temp_degF |  |  | 
HotTES | hot_supply_water_temp_degF |  |  | 
HotTES | installed_cost_us_dollars_per_gal |  |  | 
HotTES | internal_efficiency_pct |  |  | 
HotTES | macrs_bonus_pct |  |  | 
HotTES | macrs_option_years |  |  | 
HotTES | max_gal |  |  | 
HotTES | min_gal |  |  | 
HotTES | om_cost_us_dollars_per_gal |  |  | 
HotTES | soc_init_pct |  |  | 
HotTES | soc_min_pct |  |  | 
HotTES | thermal_decay_rate_fraction |  |  |
LoadProfile | annual_kwh | ElectricLoad | annual_kwh | 
LoadProfile | critical_load_pct | ElectricLoad | critical_load_pct | 
LoadProfile | critical_loads_kw | ElectricLoad | critical_loads_kw | 
LoadProfile | critical_loads_kw_is_net | ElectricLoad | critical_loads_kw_is_net | 
LoadProfile | doe_reference_name | ElectricLoad | doe_reference_name | 
LoadProfile | loads_kw | ElectricLoad | loads_kw | 
LoadProfile | loads_kw_is_net | ElectricLoad | loads_kw_is_net | 
LoadProfile | min_load_met_pct | ElectricLoad | min_load_met_annual_pct | 
LoadProfile | monthly_totals_kwh | ElectricLoad | monthly_totals_kwh | 
LoadProfile | outage_end_hour |  |  | 
LoadProfile | outage_is_major_event |  |  | 
LoadProfile | outage_start_hour |  |  |
LoadProfile | outage_end_time_step | ElectricUtility | outage_end_time_step | 
LoadProfile | outage_start_time_step | ElectricUtility | outage_start_time_step | 
LoadProfile | percent_share | ElectricLoad | blended_doe_reference_percents | 
LoadProfile | sr_required_pct |  |  |
LoadProfile | year | ElectricLoad | year | 
LoadProfileBoilerFuel | addressable_load_fraction |  |  | 
LoadProfileBoilerFuel | annual_mmbtu | SpaceHeatingLoad | annual_mmbtu | 
LoadProfileBoilerFuel | doe_reference_name | SpaceHeatingLoad | doe_reference_name | 
LoadProfileBoilerFuel | loads_mmbtu_per_hour | SpaceHeatingLoad | fuel_loads_mmbtu_per_hour | 
LoadProfileBoilerFuel | monthly_mmbtu | SpaceHeatingLoad | monthly_mmbtu | 
LoadProfileBoilerFuel | percent_share | SpaceHeatingLoad | blended_doe_reference_percents | 
LoadProfileBoilerFuel | space_heating_fraction_of_heating_load |  |  |
PV | array_type | PV | array_type | 
PV | azimuth | PV | azimuth | 
PV | can_curtail | PV | can_curtail | 
PV | can_export_beyond_site_load | PV | can_export_beyond_nem_limit | 
PV | can_net_meter | PV | can_net_meter | 
PV | can_wholesale | PV | can_wholesale | 
PV | dc_ac_ratio | PV | dc_ac_ratio | 
PV | degradation_pct | PV | degradation_fraction | 
PV | existing_kw | PV | existing_kw | 
PV | federal_itc_pct | PV | federal_itc_pct | 
PV | federal_rebate_us_dollars_per_kw | PV | federal_rebate_per_kw | 
PV | gcr | PV | gcr | 
PV | installed_cost_us_dollars_per_kw | PV | installed_cost_per_kw | 
PV | inv_eff | PV | inv_eff | 
PV | location | PV | location | 
PV | losses | PV | losses | 
PV | macrs_bonus_pct | PV | macrs_bonus_fraction | 
PV | macrs_itc_reduction | PV | macrs_itc_reduction | 
PV | macrs_option_years | PV | macrs_option_years | 
PV | max_kw | PV | max_kw | 
PV | min_kw | PV | min_kw | 
PV | module_type | PV | module_type | 
PV | om_cost_us_dollars_per_kw | PV | om_cost_per_kw | 
PV | (new in v3) | PV | operating_reserve_required_fraction |
PV | pbi_max_us_dollars | PV | production_incentive_max_benefit | 
PV | pbi_system_max_kw | PV | production_incentive_max_kw | 
PV | pbi_us_dollars_per_kwh | PV | production_incentive_per_kwh | 
PV | pbi_years | PV | production_incentive_years | 
PV | prod_factor_series_kw | PV | prod_factor_series | 
PV | pv_name | PV | name | 
PV | radius | PV | radius | 
PV | sr_required_pct |  |  |
PV | state_ibi_max_us_dollars | PV | state_ibi_max | 
PV | state_ibi_pct | PV | state_ibi_fraction | 
PV | state_rebate_max_us_dollars | PV | state_rebate_max | 
PV | state_rebate_us_dollars_per_kw | PV | state_rebate_per_kw | 
PV | tilt | PV | tilt | 
PV | utility_ibi_max_us_dollars | PV | utility_ibi_max | 
PV | utility_ibi_pct | PV | utility_ibi_fraction | 
PV | utility_rebate_max_us_dollars | PV | utility_rebate_max | 
PV | utility_rebate_us_dollars_per_kw | PV | utility_rebate_per_kw | 
Scenario | add_soc_incentive | Settings | add_soc_incentive | 
Scenario | description | Meta | description | 
Scenario | include_climate_in_objective | Settings | include_climate_in_objective | 
Scenario | include_health_in_objective | Settings | include_health_in_objective | 
Scenario | off_grid_flag | Settings | off_grid_flag | 
Scenario | time_steps_per_hour | Settings | time_steps_per_hour | 
Scenario | timeout_seconds | Settings | timeout_seconds | 
Site | address | Meta | address | 
Site | co2_emissions_reduction_max_pct | Site | CO2_emissions_reduction_max_pct | 
Site | co2_emissions_reduction_min_pct | Site | CO2_emissions_reduction_min_pct | 
Site | include_exported_elec_emissions_in_total | Site | include_exported_elec_emissions_in_total | 
Site | include_exported_renewable_electricity_in_total | Site | include_exported_renewable_electricity_in_total | 
Site | land_acres | Site | land_acres | 
Site | latitude | Site | latitude | 
Site | longitude | Site | longitude | 
Site | renewable_electricity_max_pct | Site | renewable_electricity_max_pct | 
Site | renewable_electricity_min_pct | Site | renewable_electricity_min_pct | 
Site | roof_squarefeet | Site | roof_squarefeet | 
Storage | battery_replacement_year | ElectricStorage | battery_replacement_year | 
Storage | canGridCharge | ElectricStorage | can_grid_charge | 
Storage | installed_cost_us_dollars_per_kw | ElectricStorage | installed_cost_per_kw | 
Storage | installed_cost_us_dollars_per_kwh | ElectricStorage | installed_cost_per_kwh | 
Storage | internal_efficiency_pct | ElectricStorage | internal_efficiency_pct | 
Storage | inverter_efficiency_pct | ElectricStorage | inverter_efficiency_pct | 
Storage | inverter_replacement_year | ElectricStorage | inverter_replacement_year | 
Storage | macrs_bonus_pct | ElectricStorage | macrs_bonus_pct | 
Storage | macrs_itc_reduction | ElectricStorage | macrs_itc_reduction | 
Storage | macrs_option_years | ElectricStorage | macrs_option_years | 
Storage | max_kw | ElectricStorage | max_kw | 
Storage | max_kwh | ElectricStorage | max_kwh | 
Storage | min_kw | ElectricStorage | min_kw | 
Storage | min_kwh | ElectricStorage | min_kwh | 
Storage | rectifier_efficiency_pct | ElectricStorage | rectifier_efficiency_pct | 
Storage | replace_cost_us_dollars_per_kw | ElectricStorage | replace_cost_per_kw | 
Storage | replace_cost_us_dollars_per_kwh | ElectricStorage | replace_cost_per_kwh | 
Storage | soc_init_pct | ElectricStorage | soc_init_pct | 
Storage | soc_min_pct | ElectricStorage | soc_min_pct | 
Storage | total_itc_pct | ElectricStorage | total_itc_pct | 
Storage | total_rebate_us_dollars_per_kw | ElectricStorage | total_rebate_per_kw | 
Storage | total_rebate_us_dollars_per_kwh | ElectricStorage | total_rebate_per_kwh | 
Wind | can_curtail | Wind | can_curtail | 
Wind | can_net_meter | Wind | can_net_meter | 
Wind | can_wholesale | Wind | can_wholesale | 
Wind | federal_itc_pct | Wind | federal_itc_pct | 
Wind | federal_rebate_us_dollars_per_kw | Wind | federal_rebate_per_kw | 
Wind | federal_rebate_us_dollars_per_kw | Wind | installed_cost_per_kw | 
Wind | federal_rebate_us_dollars_per_kw | Wind | macrs_bonus_pct | 
Wind | federal_rebate_us_dollars_per_kw | Wind | macrs_itc_reduction | 
Wind | federal_rebate_us_dollars_per_kw | Wind | macrs_option_years | 
Wind | federal_rebate_us_dollars_per_kw | Wind | max_kw | 
Wind | federal_rebate_us_dollars_per_kw | Wind | min_kw | 
Wind | om_cost_us_dollars_per_kw | Wind | om_cost_per_kw | 
Wind | pbi_max_us_dollars | Wind | production_incentive_max_benefit | 
Wind | pbi_system_max_kw | Wind | production_incentive_max_kw | 
Wind | pbi_us_dollars_per_kwh | Wind | production_incentive_per_kwh | 
Wind | pbi_years | Wind | production_incentive_years | 
Wind | pressure_atmospheres | Wind | pressure_atmospheres | 
Wind | prod_factor_series_kw | Wind | prod_factor_series | 
Wind | size_class | Wind | size_class | 
Wind | state_ibi_max_us_dollars | Wind | state_ibi_max | 
Wind | state_ibi_pct | Wind | state_ibi_pct | 
Wind | state_rebate_max_us_dollars | Wind | state_rebate_max | 
Wind | state_rebate_us_dollars_per_kw | Wind | state_rebate_per_kw | 
Wind | temperature_celsius | Wind | temperature_celsius | 
Wind | utility_ibi_max_us_dollars | Wind | utility_ibi_max | 
Wind | utility_ibi_pct | Wind | utility_ibi_pct | 
Wind | utility_rebate_max_us_dollars | Wind | utility_rebate_max | 
Wind | utility_rebate_us_dollars_per_kw | Wind | utility_rebate_per_kw | 
Wind | wind_direction_degrees | Wind | wind_direction_degrees | 
Wind | wind_meters_per_sec | Wind | wind_meters_per_sec | 
 
 
 
 
LoadProfileChillerThermal | annual_fraction |  |  | 
LoadProfileChillerThermal | annual_tonhour |  |  | 
LoadProfileChillerThermal | chiller_cop |  |  | 
LoadProfileChillerThermal | doe_reference_name |  |  | 
LoadProfileChillerThermal | loads_fraction |  |  | 
LoadProfileChillerThermal | loads_ton |  |  | 
LoadProfileChillerThermal | monthly_fraction |  |  | 
LoadProfileChillerThermal | monthly_tonhour |  |  | 
LoadProfileChillerThermal | percent_share |  |  | 
NewBoiler | boiler_efficiency |  |  | 
NewBoiler | can_supply_steam_turbine |  |  | 
NewBoiler | emissions_factor_lb_CO2_per_mmbtu |  |  | 
NewBoiler | emissions_factor_lb_NOx_per_mmbtu |  |  | 
NewBoiler | emissions_factor_lb_PM25_per_mmbtu |  |  | 
NewBoiler | emissions_factor_lb_SO2_per_mmbtu |  |  | 
NewBoiler | installed_cost_us_dollars_per_mmbtu_per_hr |  |  | 
NewBoiler | macrs_bonus_pct |  |  | 
NewBoiler | macrs_option_years |  |  | 
NewBoiler | max_mmbtu_per_hr |  |  | 
NewBoiler | min_mmbtu_per_hr |  |  | 
NewBoiler | om_cost_us_dollars_per_mmbtu |  |  | 
NewBoiler | om_cost_us_dollars_per_mmbtu_per_hr |  |  |  
Scenario | optimality_tolerance_bau |  |  | 
Scenario | optimality_tolerance_techs |  |  | 
Scenario | user_uuid |  |  | 
Scenario | webtool_uuid |  |  | 
Site | elevation_ft |  |  | 
Site | outdoor_air_temp_degF |  |  | 
SteamTurbine | can_curtail |  |  | 
SteamTurbine | can_export_beyond_site_load |  |  | 
SteamTurbine | can_net_meter |  |  | 
SteamTurbine | can_wholesale |  |  | 
SteamTurbine | electric_produced_to_thermal_consumed_ratio |  |  | 
SteamTurbine | gearbox_generator_efficiency |  |  | 
SteamTurbine | inlet_steam_pressure_psig |  |  | 
SteamTurbine | inlet_steam_superheat_degF |  |  | 
SteamTurbine | inlet_steam_temperature_degF |  |  | 
SteamTurbine | installed_cost_us_dollars_per_kw |  |  | 
SteamTurbine | is_condensing |  |  | 
SteamTurbine | isentropic_efficiency |  |  | 
SteamTurbine | macrs_bonus_pct |  |  | 
SteamTurbine | macrs_option_years |  |  | 
SteamTurbine | max_kw |  |  | 
SteamTurbine | min_kw |  |  | 
SteamTurbine | net_to_gross_electric_ratio |  |  | 
SteamTurbine | om_cost_us_dollars_per_kw |  |  | 
SteamTurbine | om_cost_us_dollars_per_kwh |  |  | 
SteamTurbine | outlet_steam_min_vapor_fraction |  |  | 
SteamTurbine | outlet_steam_pressure_psig |  |  | 
SteamTurbine | size_class |  |  | 
SteamTurbine | thermal_produced_to_thermal_consumed_ratio |  |  | 
Wind | can_export_beyond_site_load |  |  | 
Wind | installed_cost_us_dollars_per_kw |  |  | 
Wind | macrs_bonus_pct |  |  | 
Wind | macrs_itc_reduction |  |  | 
Wind | macrs_option_years |  |  | 
Wind | max_kw |  |  | 
Wind | min_kw |  |  | 
|  |  | Wind | can_export_beyond_nem_limit |
|  |  | Wind | operating_reserve_required_pct |
 |  |  | DomesticHotWaterLoad | annual_mmbtu | 
 |  |  | DomesticHotWaterLoad | blended_doe_reference_names | 
 |  |  | DomesticHotWaterLoad | blended_doe_reference_percents | 
 |  |  | DomesticHotWaterLoad | doe_reference_name | 
 |  |  | DomesticHotWaterLoad | fuel_loads_mmbtu_per_hour | 
 |  |  | DomesticHotWaterLoad | monthly_mmbtu | 
 |  |  | ElectricLoad | blended_doe_reference_names | 
 |  |  | ElectricLoad | operating_reserve_required_pct | 
 |  |  | ElectricTariff | export_rate_beyond_net_metering_limit | 
 |  |  | ElectricTariff | wholesale_rate | 
 |  |  | ElectricUtility | emissions_region | 
 |  |  | ExistingBoiler | fuel_cost_per_mmbtu |   
 |  |  | Settings | optimality_tolerance | 
 |  |  | Settings | run_bau | 
 |  |  | SpaceHeatingLoad | blended_doe_reference_names | 
 



# Outputs

This section the transition of output JSON between legacy REO and v3 REopt API. Users who consume outputs from v3 REopt API will need to look for parent keys and field names given under "JOB field parent" and "JOB field name" columns.

| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
| Generator | fuel_used_gal | Generator | average_annual_fuel_used_gal |
| Generator | year_one_variable_om_cost_us_dollars | Generator | year_one_variable_om_cost_before_tax |
| Generator | year_one_fuel_cost_us_dollars | Generator | year_one_fuel_cost_before_tax |
| Generator | year_one_fixed_om_cost_us_dollars | Generator | year_one_fixed_om_cost_before_tax |
| Generator | total_variable_om_cost_us_dollars | Generator | lifecycle_variable_om_cost_after_tax |
| Generator | total_fuel_cost_us_dollars | Generator | lifecycle_fuel_cost_after_tax |
| Generator | total_fixed_om_cost_us_dollars | Generator | lifecycle_fixed_om_cost_after_tax |
|  |  | Wind | lifecycle_om_cost_after_tax |
|  |  | Wind | year_one_om_cost_before_tax |
|  |  | PV | lifecycle_om_cost_after_tax |
| ElectricTariff | year_one_coincident_peak_cost_us_dollars | ElectricTariff | year_one_coincident_peak_cost_before_tax |
| ElectricTariff | year_one_coincident_peak_cost_bau_us_dollars | ElectricTariff | year_one_coincident_peak_cost_before_tax_bau |
| ElectricTariff | total_coincident_peak_cost_us_dollars | ElectricTariff | lifecycle_coincident_peak_cost_after_tax |
| ElectricTariff | total_coincident_peak_cost_bau_us_dollars | ElectricTariff | lifecycle_coincident_peak_cost_after_tax_bau |
| ElectricTariff | year_one_chp_standby_cost_us_dollars | ElectricTariff | year_one_chp_standby_cost_before_tax |
| ElectricTariff | total_chp_standby_cost_us_dollars | ElectricTariff | lifecycle_chp_standby_cost_after_tax |
| ElectricTariff | year_one_energy_cost_us_dollars | ElectricTariff | year_one_energy_cost_before_tax  |
| ElectricTariff | year_one_demand_cost_us_dollars | ElectricTariff | year_one_demand_cost_before_tax  |
| ElectricTariff | year_one_fixed_cost_us_dollars | ElectricTariff | year_one_fixed_cost_before_tax  |
| ElectricTariff | year_one_min_charge_adder_us_dollars | ElectricTariff | year_one_min_charge_adder_before_tax  |
| ElectricTariff | year_one_energy_cost_bau_us_dollars | ElectricTariff | year_one_energy_cost_before_tax_bau |
| ElectricTariff | year_one_demand_cost_bau_us_dollars | ElectricTariff | year_one_demand_cost_before_tax_bau |
| ElectricTariff | year_one_fixed_cost_bau_us_dollars | ElectricTariff | year_one_fixed_cost_before_tax_bau |
| ElectricTariff | year_one_min_charge_adder_bau_us_dollars | ElectricTariff | year_one_min_charge_adder_before_tax_bau |
| ElectricTariff | total_energy_cost_us_dollars | ElectricTariff | lifecycle_energy_cost_after_tax |
| ElectricTariff | total_demand_cost_us_dollars | ElectricTariff | lifecycle_demand_cost_after_tax |
| ElectricTariff | total_fixed_cost_us_dollars | ElectricTariff | lifecycle_fixed_cost_after_tax |
| ElectricTariff | total_min_charge_adder_us_dollars | ElectricTariff | lifecycle_min_charge_adder_after_tax |
| ElectricTariff | total_energy_cost_bau_us_dollars | ElectricTariff | lifecycle_energy_cost_after_tax_bau |
| ElectricTariff | total_demand_cost_bau_us_dollars | ElectricTariff | lifecycle_demand_cost_after_tax_bau |
| ElectricTariff | total_fixed_cost_bau_us_dollars | ElectricTariff | lifecycle_fixed_cost_after_tax_bau |
| ElectricTariff | total_min_charge_adder_bau_us_dollars | ElectricTariff | lifecycle_min_charge_adder_after_tax_bau |
| ElectricTariff | total_export_benefit_us_dollars | ElectricTariff | lifecycle_export_benefit_after_tax |
| ElectricTariff | total_export_benefit_bau_us_dollars | ElectricTariff | lifecycle_export_benefit_after_tax_bau |
| ElectricTariff | year_one_bill_us_dollars | ElectricTariff | year_one_bill_before_tax |
| ElectricTariff | year_one_bill_bau_us_dollars | ElectricTariff | year_one_bill_before_tax_bau |
| ElectricTariff | year_one_export_benefit_us_dollars | ElectricTariff | year_one_export_benefit_before_tax |
| ElectricTariff | year_one_export_benefit_bau_us_dollars | ElectricTariff | year_one_export_benefit_before_tax_bau |
| LoadProfile | load_met_pct | ElectricLoad | offgrid_load_met_pct |
| LoadProfile | total_sr_required | ElectricLoad | offgrid_annual_oper_res_required_series_kwh |
| LoadProfile | total_sr_provided | ElectricLoad | offgrid_annual_oper_res_provided_series_kwh |
| LoadProfile | load_met_pct | ElectricLoad | offgrid_load_met_series_kw |
|  |  | Financial | lifecycle_capital_costs_plus_om_after_tax  |
| Financial | total_om_costs_bau_us_dollars | Financial | lifecycle_om_costs_before_tax_bau  |
|  |  | Financial | lifecycle_generation_tech_capital_costs  |
|  |  | Financial | lifecycle_storage_capital_costs  |
| Financial | total_om_costs_us_dollars | Financial | lifecycle_om_costs_after_tax  |
| FuelTariff | total_fuel_cost_us_dollars | Financial | lifecycle_fuel_costs_after_tax  |
| ElectricTariff | total_chp_standby_cost_us_dollars | Financial | lifecycle_chp_standby_cost_after_tax  |
|  |  | Financial | lifecycle_elecbill_after_tax  |
| Financial | total_production_incentive_after_tax | Financial | lifecycle_production_incentive_after_tax  |
|  |  | Financial | lifecycle_offgrid_other_annual_costs_after_tax  |
|  |  | Financial | lifecycle_offgrid_other_capital_costs  |
|  |  | Financial | lifecycle_outage_cost  |
|  |  | Financial | lifecycle_MG_upgrade_and_fuel_cost  |
| Financial | replacement_costs | Financial | replacements_future_cost_after_tax  |
|  |  | Financial | replacements_present_cost_after_tax  |
| Financial | microgrid_lcoe_us_dollars_per_kwh | Financial | offgrid_microgrid_lcoe_dollars_per_kwh  |
| Site | annual_renewable_electricity_kwh | Site | annual_renewable_electricity_kwh | 
| Site | annual_renewable_electricity_pct | Site | renewable_electricity_pct | 
| Site | annual_total_renewable_energy_pct | Site | total_renewable_energy_pct | 
| Site | year_one_emissions_tCO2 | Site | year_one_emissions_tonnes_CO2 | 
| Site | year_one_emissions_tNOx | Site | year_one_emissions_tonnes_NOx | 
| Site | year_one_emissions_tSO2 | Site | year_one_emissions_tonnes_SO2 | 
| Site | year_one_emissions_tPM25 | Site | year_one_emissions_tonnes_PM25 | 
| Site | year_one_emissions_from_fuelburn_tCO2 | Site | year_one_emissions_from_fuelburn_tonnes_CO2 | 
| Site | year_one_emissions_from_fuelburn_tNOx | Site | year_one_emissions_from_fuelburn_tonnes_NOx | 
| Site | year_one_emissions_from_fuelburn_tSO2 | Site | year_one_emissions_from_fuelburn_tonnes_SO2 | 
| Site | year_one_emissions_from_fuelburn_tPM25 | Site | year_one_emissions_from_fuelburn_tonnes_PM25 | 
| Site | lifecycle_emissions_cost_CO2 | Site | lifecycle_emissions_climate_cost | 
| Site | lifecycle_emissions_cost_Health | Site | lifecycle_emissions_health_cost | 
| Site | lifecycle_emissions_tCO2 | Site | lifecycle_emissions_tonnes_CO2 | 
| Site | lifecycle_emissions_tNOx | Site | lifecycle_emissions_tonnes_NOx | 
| Site | lifecycle_emissions_tSO2 | Site | lifecycle_emissions_tonnes_SO2 | 
| Site | lifecycle_emissions_tPM25 | Site | lifecycle_emissions_tonnes_PM25 | 
| Site | lifecycle_emissions_from_fuelburn_tCO2 | Site | lifecycle_emissions_from_fuelburn_tonnes_CO2 | 
| Site | lifecycle_emissions_from_fuelburn_tNOx | Site | lifecycle_emissions_from_fuelburn_tonnes_NOx | 
| Site | lifecycle_emissions_from_fuelburn_tSO2 | Site | lifecycle_emissions_from_fuelburn_tonnes_SO2 | 
| Site | lifecycle_emissions_from_fuelburn_tPM25 | Site | lifecycle_emissions_from_fuelburn_tonnes_PM25 | 
| Site | annual_renewable_electricity_kwh_bau | Site | annual_renewable_electricity_kwh_bau |
| Site | annual_renewable_electricity_pct_bau | Site | renewable_electricity_pct_bau |
| Site | annual_total_renewable_energy_pct_bau | Site | total_renewable_energy_pct_bau |
| Site | year_one_emissions_tCO2_bau | Site | year_one_emissions_tonnes_CO2_bau |
| Site | year_one_emissions_tNOx_bau | Site | year_one_emissions_tonnes_NOx_bau |
| Site | year_one_emissions_tSO2_bau | Site | year_one_emissions_tonnes_SO2_bau |
| Site | year_one_emissions_tPM25_bau | Site | year_one_emissions_tonnes_PM25_bau |
| Site | year_one_emissions_from_fuelburn_tCO2_bau | Site | year_one_emissions_from_fuelburn_tonnes_CO2_bau |
| Site | year_one_emissions_from_fuelburn_tNOx_bau | Site | year_one_emissions_from_fuelburn_tonnes_NOx_bau |
| Site | year_one_emissions_from_fuelburn_tSO2_bau | Site | year_one_emissions_from_fuelburn_tonnes_SO2_bau |
| Site | year_one_emissions_from_fuelburn_tPM25_bau | Site | year_one_emissions_from_fuelburn_tonnes_PM25_bau |
| Site | lifecycle_emissions_cost_CO2_bau | Site | lifecycle_emissions_climate_cost_bau |
| Site | lifecycle_emissions_cost_Health_bau | Site | lifecycle_emissions_health_cost_bau |
| Site | lifecycle_emissions_tCO2_bau | Site | lifecycle_emissions_tonnes_CO2_bau |
| Site | lifecycle_emissions_tNOx_bau | Site | lifecycle_emissions_tonnes_NOx_bau |
| Site | lifecycle_emissions_tSO2_bau | Site | lifecycle_emissions_tonnes_SO2_bau |
| Site | lifecycle_emissions_tPM25_bau | Site | lifecycle_emissions_tonnes_PM25_bau |
| Site | lifecycle_emissions_from_fuelburn_tCO2_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_CO2_bau |
| Site | lifecycle_emissions_from_fuelburn_tNOx_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_NOx_bau |
| Site | lifecycle_emissions_from_fuelburn_tSO2_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_SO2_bau |
| Site | lifecycle_emissions_from_fuelburn_tPM25_bau | Site | lifecycle_emissions_from_fuelburn_tonnes_PM25_bau |
| Site | lifecycle_emissions_reduction_CO2_pct  | Site | lifecycle_emissions_reduction_CO2_pct | 


