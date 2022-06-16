import os
import re
import pandas as pd
from tabulate import tabulate
import numpy as np


def swapPositions(list, pos1, pos2):
    list[pos1], list[pos2] = list[pos2], list[pos1]
    return list


def extract_info(str_file):
    str_file = re.split('(class )', str_file)  # list of strings
    str_file.pop(0)  # remove copy right info
    str_file_ = str()
    for k in str_file:
        str_file_ += k  # why append all strings back together?
    str_file = str_file_
    rows = re.findall('^    [a-zA-Z0-9_=]+', str_file, flags=re.MULTILINE)
    columns = re.split('^    [a-zA-Z0-9_=]+', str_file, flags=re.MULTILINE)
    # getting rid of tab space in rows list
    for j, k in enumerate(rows):
        l = k.replace('    ', '')
        rows[j] = l

    my_dict = dict()
    for j, k in enumerate(rows):
        if 'name' == k:
            name = re.search(r"\"([A-Za-z0-9_]+)\"", columns[j + 1]).group(1)
            my_dict[name] = dict()
    current_name = None
    for j, k in enumerate(rows):
        try:
            if 'name' == k:
                current_name = re.search(r"\"([A-Za-z0-9_]+)\"", columns[j + 1]).group(1)
            if 'run_uuid' in k:
                pass
            if isinstance(current_name, str):
                my_dict[current_name][k] = dict()
                my_dict[current_name][k]['Dependency'] = current_name
                if 'possible_sets' in k:
                    sets = columns[j + 1]
                    sets = sets.replace('"]', '}')
                    sets = sets.replace('["', '{')
                    sets = " ".join(sets.split())
                    sets = re.search('(?<=\[)(.*?)(?=\s*\])', sets).group(1)
                    sets = sets.replace('}', '"]')
                    sets = sets.replace('{', '["')
                    my_dict[current_name]['possible_sets']['Description'] = sets
                if 'Integer' in columns[j + 1]:
                    my_dict[current_name][k]['Type'] = 'Integer'
                if 'Float' in columns[j + 1]:
                    my_dict[current_name][k]['Type'] = 'Float'
                if 'Array' and 'Float' in columns[j + 1]:
                    my_dict[current_name][k]['Type'] = 'List of Float'
                if 'Array' and 'Text' in columns[j + 1]:
                    my_dict[current_name][k]['Type'] = 'List of String'
                if 'Text' in columns[j + 1]:
                    my_dict[current_name][k]['Type'] = 'String'
                if 'MinValueValidator' in columns[j + 1]:
                    my_dict[current_name][k]['Min'] = float(re.search('(?<=MinValueValidator\()(.*?)(?=\s*\))', columns[j + 1]).
                                                            group(1))
                if 'MaxValueValidator' in columns[j + 1]:
                    my_dict[current_name][k]['Max'] = float(re.search('(?<=MaxValueValidator\()(.*?)(?=\s*\))', columns[j + 1]).
                                                            group(1))
                if 'default=' in columns[j + 1]:
                    default_list = re.findall('(?<=default\=)(.*?)(?=\s*\,)', columns[j + 1])
                    if len(default_list) == 0:
                        default_list = re.findall('(?<=default\=)(.*?)(?=\s*\))', columns[j + 1])
                    my_dict[current_name][k]['Default'] = default_list[0]
                if 'help_text' in columns[j + 1]:
                    #  differentiate the cases one line or more than one line
                    if '")' in columns[j + 1]:
                        s = columns[j + 1]
                        s = s.replace('("', '{')
                        s = s.replace('")', '}')
                        s = s.replace('"', '')
                        s = s.replace('\n', '')
                        text = re.search('(?<=text=\{)(.*?)(?=\s*\})', s)
                        if text is not None:
                            text = text.group(1)
                            text = " ".join(text.split())
                            my_dict[current_name][k]['Description'] = text
                    else:
                        s = columns[j + 1]
                        text = re.search('(?<=text=\")(.*?)(?=\s*\")', s)
                        if text is not None:
                            text = text.group(1)
                            text = " ".join(text.split())
                            my_dict[current_name][k]['Description'] = text
        except Exception as e:
            print(e)
            pass
    return my_dict


# split by class ?
def create_frame(dict):
    replacements_ = None
    df = pd.DataFrame(dict)
    df = df.transpose()
    df['Dependency'] = ""
    row_list = list(df.index)
    for k in row_list:
        if k == 'name':
            df = df.drop('name')
        if k == 'def':
            df = df.drop('def')
        if k == 'run_uuid':
            df = df.drop('run_uuid')
    row_list = list(df.index)
    for k in row_list:
        if k == 'possible_sets':
            replacements_ = df.loc["possible_sets"]
            replacements_ = list(eval(replacements_.loc['Description']))
    if isinstance(replacements_, list):
        for replacements in replacements_:
            for l in replacements:
                for j in row_list:
                    if l == j:
                        if len(replacements) > 1:
                            df['Dependency'].loc[l] = [k for k in replacements if k not in l]
                        df = df.rename(index={j: '**' + j + '** ' + '<br> *Required, replacement(s) available*'})
    row_list_ = list(df.index)
    for k in row_list:
        if k in row_list_:
            df = df.rename(index={k: '**' + k + '**'})
    #  getting rid of empty columns and replacing remaining NaN by ''
    df = df.replace('', np.nan, regex=True)
    df.dropna(how='all', axis=1, inplace=True)
    df = df.replace(np.nan, '', regex=True)
    columns = [k for k in list(df.columns)]
    if 'Description' in columns:
        pos = columns.index('Description')
        columns = swapPositions(columns, 0, pos)
        df = df.reindex(columns=columns)
    if 'Type' in columns:
        pos = columns.index('Type')
        columns = swapPositions(columns, 1, pos)
        df = df.reindex(columns=columns)
    if 'Default' in columns:
        pos = columns.index('Default')
        columns = swapPositions(columns, 2, pos)
        df = df.reindex(columns=columns)
    if 'Min' in columns:
        pos = columns.index('Min')
        columns = swapPositions(columns, 3, pos)
        df = df.reindex(columns=columns)
    if 'Max' in columns:
        pos = columns.index('Max')
        columns = swapPositions(columns, 4, pos)
        df = df.reindex(columns=columns)
    for j, k in enumerate(df['Default']):
        if ')' in k:
            df['Default'][j] = k.replace(')', '')

    # TODO: maybe forcing the string type default column to avoid trouble in Default with tabulate and shorter numbers
    #   in max (1.0e8 instead of 100000000.0 if pandas detects floats)
    return df


def create_table(df):
    table = tabulate(df, tablefmt="pipe", headers="keys", disable_numparse=True)
    return table


def fill_md_file():
    md_file = str('\n ')
    str_file = open("models.txt", "r")
    str_file = str_file.read()
    info_dict = extract_info(str_file)
    class_list = list(info_dict.keys())
    for k in class_list:
        try:
            df = create_frame(info_dict[k])
            title = '### <a name={}></a>{} \n \n'.format(k, k)
            table = create_table(df) + '\n \n'
            md_file += title + table
        except:
            pass
    input_list = '# API Inputs \n' \
                 'The inputs schema defines how a job submitted to the job endpoint can be submitted. Inputs are ' \
                 'replicated in results responses to make rerunning and validating jobs easier.\n'
    for k in class_list:
        input_list += '\n - [{}](#{})'.format(k,k)
    md_file = input_list + md_file
    return md_file


md_file = fill_md_file()

