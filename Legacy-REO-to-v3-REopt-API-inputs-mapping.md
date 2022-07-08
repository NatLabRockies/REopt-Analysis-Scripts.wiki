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
|  |  | Financial | offgrid_other_capital_costs |
|  |  | Financial | offgrid_other_annual_costs |
|  |  | ElectricLoad | operating_reserve_required_pct |
|  |  | ElectricLoad | min_load_met_annual_pct |
|  |  | PV | operating_reserve_required_pct |
|  |  | Generator | replacement_year |
|  |  | Generator | replace_cost_per_kw |
|  |  | ElectricTariff | coincident_peak_load_active_time_steps |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

# Outputs

This section the transition of output JSON between legacy REO and v3 REopt API. Users who consume outputs from v3 REopt API will need to look for parent keys and field names given under "JOB field parent" and "JOB field name" columns.

| REO field parent | REO field name | JOB field parent | JOB field name |
| ----------- | ----------- | ----------- | ----------- |
|  |  | Generator | average_annual_fuel_used_gal |
|  |  | Generator | year_one_variable_om_cost_before_tax |
|  |  | Generator | year_one_fuel_cost_before_tax |
|  |  | Generator | year_one_fixed_om_cost_before_tax |
|  |  | Generator | lifecycle_variable_om_cost_after_tax |
|  |  | Generator | lifecycle_fuel_cost_after_tax |
|  |  | Generator | lifecycle_fixed_om_cost_after_tax |
|  |  | Wind | lifecycle_om_cost_after_tax |
|  |  | Wind | year_one_om_cost_before_tax |
|  |  | PV | lifecycle_om_cost_after_tax |
|  |  | ElectricTariff | year_one_coincident_peak_cost_before_tax |
|  |  | ElectricTariff | year_one_coincident_peak_cost_before_tax_bau |
|  |  | ElectricTariff | lifecycle_coincident_peak_cost_after_tax |
|  |  | ElectricTariff | lifecycle_coincident_peak_cost_after_tax_bau |
|  |  | ElectricTariff | year_one_chp_standby_cost_before_tax |
|  |  | ElectricTariff | lifecycle_chp_standby_cost_after_tax |
|  |  | ElectricTariff | year_one_energy_cost_before_tax  |
|  |  | ElectricTariff | year_one_demand_cost_before_tax  |
|  |  | ElectricTariff | year_one_fixed_cost_before_tax  |
|  |  | ElectricTariff | year_one_min_charge_adder_before_tax  |
|  |  | ElectricTariff | year_one_energy_cost_before_tax_bau |
|  |  | ElectricTariff | year_one_demand_cost_before_tax_bau |
|  |  | ElectricTariff | year_one_fixed_cost_before_tax_bau |
|  |  | ElectricTariff | year_one_min_charge_adder_before_tax_bau |
|  |  | ElectricTariff | lifecycle_energy_cost_after_tax |
|  |  | ElectricTariff | lifecycle_demand_cost_after_tax |
|  |  | ElectricTariff | lifecycle_fixed_cost_after_tax |
|  |  | ElectricTariff | lifecycle_min_charge_adder_after_tax |
|  |  | ElectricTariff | lifecycle_energy_cost_after_tax_bau |
|  |  | ElectricTariff | lifecycle_demand_cost_after_tax_bau |
|  |  | ElectricTariff | lifecycle_fixed_cost_after_tax_bau |
|  |  | ElectricTariff | lifecycle_min_charge_adder_after_tax_bau |
|  |  | ElectricTariff | lifecycle_export_benefit_after_tax |
|  |  | ElectricTariff | lifecycle_export_benefit_after_tax_bau |
|  |  | ElectricTariff | year_one_bill_before_tax |
|  |  | ElectricTariff | year_one_bill_before_tax_bau |
|  |  | ElectricTariff | year_one_export_benefit_before_tax |
|  |  | ElectricTariff | year_one_export_benefit_before_tax_bau |
|  |  | ElectricLoad | offgrid_load_met_pct |
|  |  | ElectricLoad | offgrid_annual_oper_res_required_series_kwh |
|  |  | ElectricLoad | offgrid_annual_oper_res_provided_series_kwh |
|  |  | ElectricLoad | offgrid_load_met_series_kw |
|  |  | Financial | lifecycle_capital_costs_plus_om_after_tax  |
|  |  | Financial | lifecycle_om_costs_before_tax_bau  |
|  |  | Financial | lifecycle_generation_tech_capital_costs  |
|  |  | Financial | lifecycle_storage_capital_costs  |
|  |  | Financial | lifecycle_om_costs_after_tax  |
|  |  | Financial | lifecycle_fuel_costs_after_tax  |
|  |  | Financial | lifecycle_chp_standby_cost_after_tax  |
|  |  | Financial | lifecycle_elecbill_after_tax  |
|  |  | Financial | lifecycle_production_incentive_after_tax  |
|  |  | Financial | lifecycle_offgrid_other_annual_costs_after_tax  |
|  |  | Financial | lifecycle_offgrid_other_capital_costs  |
|  |  | Financial | lifecycle_outage_cost  |
|  |  | Financial | lifecycle_MG_upgrade_and_fuel_cost  |
|  |  | Financial | replacements_future_cost_after_tax  |
|  |  | Financial | replacements_present_cost_after_tax  |
|  |  | Financial | offgrid_microgrid_lcoe_dollars_per_kwh  |
|  |  |  |  |

