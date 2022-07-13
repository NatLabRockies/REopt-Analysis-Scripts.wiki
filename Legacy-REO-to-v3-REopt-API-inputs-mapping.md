This page explains how REopt inputs have changed from legacy REO API to new v3 REopt API. The inputs section details how the inputs processing has changed between legacy REO and v3 REopt API. Users who want to use ve REopt API will have to set up their input JSON scenarios per the "JOB field parent" and "JOB field name" columns. For example `LoadProfileBoilerFuel` -> `doe_reference_name` field in REO app has moved to `SpaceHeatingLoad` key in the JOB app.

# Inputs
| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
| Boiler | max_thermal_factor_on_peak_load | ExistingBoiler | max_thermal_factor_on_peak_load |
| Boiler | existing_boiler_production_type_steam_or_hw | ExistingBoiler  | production_type |
| Boiler | boiler_efficiency | ExistingBoiler | efficiency |
| Boiler | can_supply_steam_turbine | ExistingBoiler | can_supply_steam_turbine |
| Boiler | emissions_factor_lb_CO2_per_mmbtu |  |  |
| Boiler | emissions_factor_lb_NOx_per_mmbtu |  |  |
| Boiler | emissions_factor_lb_SO2_per_mmbtu |  |  |
| Boiler | emissions_factor_lb_PM25_per_mmbtu |  |  |
| LoadProfileBoilerFuel | doe_reference_name | SpaceHeatingLoad | doe_reference_name |
| LoadProfileBoilerFuel | doe_reference_name | SpaceHeatingLoad | blended_doe_reference_names |
| LoadProfileBoilerFuel | annual_mmbtu | SpaceHeatingLoad | annual_mmbtu |
| LoadProfileBoilerFuel | monthly_mmbtu | SpaceHeatingLoad | monthly_mmbtu |
| LoadProfileBoilerFuel | loads_mmbtu_per_hour | SpaceHeatingLoad | fuel_loads_mmbtu_per_hour |
| LoadProfileBoilerFuel | percent_share | SpaceHeatingLoad | blended_doe_reference_percents |
| LoadProfileBoilerFuel | addressable_load_fraction |  |  |
| LoadProfileBoilerFuel | space_heating_fraction_of_heating_load |  |  |
| FuelTariff | existing_boiler_fuel_type | ExistingBoiler | fuel_type |
| FuelTariff | boiler_fuel_blended_annual_rates_us_dollars_per_mmbtu | ExistingBoiler | fuel_cost_per_mmbtu |
| FuelTariff | boiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu | ExistingBoiler | fuel_cost_per_mmbtu |
| FuelTariff | boiler_fuel_percent_RE |  |  |
| FuelTariff | chp_fuel_type |  |  |
| FuelTariff | chp_fuel_blended_annual_rates_us_dollars_per_mmbtu |  |  |
| FuelTariff | chp_fuel_blended_monthly_rates_us_dollars_per_mmbtu |  |  |
| FuelTariff | newboiler_fuel_type | Boiler | fuel_type |
| FuelTariff | newboiler_fuel_percent_RE |  |  |
| FuelTariff | newboiler_fuel_blended_annual_rates_us_dollars_per_mmbtu | Boiler | fuel_cost_per_mmbtu |
| FuelTariff | newboiler_fuel_blended_monthly_rates_us_dollars_per_mmbtu | Boiler | fuel_cost_per_mmbtu |
| FuelTariff | chp_fuel_percent_RE |  |  |
| NewBoiler | min_mmbtu_per_hr | Boiler | min_mmbtu_per_hour |
| NewBoiler | max_mmbtu_per_hr | Boiler | max_mmbtu_per_hr |
| NewBoiler | boiler_efficiency | Boiler | efficiency |
| NewBoiler | can_supply_steam_turbine | Boiler | can_supply_steam_turbine |
| NewBoiler | installed_cost_us_dollars_per_mmbtu_per_hr | Boiler | installed_cost_per_mmbtu_per_hour |
| NewBoiler | om_cost_us_dollars_per_mmbtu_per_hr | Boiler | om_cost_per_mmbtu_per_hour |
| NewBoiler | om_cost_us_dollars_per_mmbtu | Boiler | om_cost_per_mmbtu |
| NewBoiler | emissions_factor_lb_CO2_per_mmbtu |  |  |
| NewBoiler | emissions_factor_lb_NOx_per_mmbtu |  |  |
| NewBoiler | emissions_factor_lb_SO2_per_mmbtu |  |  |
| NewBoiler | emissions_factor_lb_PM25_per_mmbtu |  |  |
| NewBoiler | macrs_option_years | Boiler | macrs_option_years |
| NewBoiler | macrs_bonus_pct | Boiler | macrs_bonus_pct |
| Scenario | off_grid_flag | Settings | off_grid_flag |
| Financial | other_capital_costs_us_dollars | Financial | offgrid_other_capital_costs |
| Financial  | other_annual_costs_us_dollars_per_year  | Financial | offgrid_other_annual_costs |
| LoadProfile | sr_required_pct | ElectricLoad | operating_reserve_required_pct |
| LoadProfile | min_load_met_pct | ElectricLoad | min_load_met_annual_pct |
| PV | sr_required_pct | PV | operating_reserve_required_pct |
| Generator | useful_life_years | Generator | replacement_year |
|  |  | Generator | replace_cost_per_kw |
| ElectricTariff | coincident_peak_load_active_timesteps | ElectricTariff | coincident_peak_load_active_time_steps |
| Scenario | include_climate_in_objective | Settings | include_climate_in_objective |
| Scenario | include_health_in_objective | Settings | include_health_in_objective |
| Site | CO2_emissions_reduction_max_pct | Site | CO2_emissions_reduction_max_pct |
| Site | CO2_emissions_reduction_min_pct | Site | CO2_emissions_reduction_min_pct |
| Site | include_exported_elec_emissions_in_total | Site | include_exported_elec_emissions_in_total |
| Site | include_exported_renewable_electricity_in_total | Site | include_exported_renewable_electricity_in_total |
| Site | renewable_electricity_max_pct | Site | renewable_electricity_max_pct |
| Site | renewable_electricity_min_pct | Site | renewable_electricity_min_pct |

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


