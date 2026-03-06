import numpy as np
import pandas as pd
import random

num_projects = 3000
def generate_idea_features():
        team_size = random.randint(1,10)
        deadline_weeks = random.randint(2,24)
        expected_users_scale = random.randint(1,4)
        return team_size, deadline_weeks, expected_users_scale

def generate_api_features():
        total_endpoints = random.randint(5,60)
        auth_ratio = random.uniform(0.2,1.0)
        crud_score = random.uniform(0.4,1.0)
        return total_endpoints, auth_ratio, crud_score

def generate_database_features():
        total_tables = random.randint(2,15)
        avg_columns = random.randint(3,10)
        relationships = random.randint(0,12)
        return total_tables, avg_columns, relationships

def generate_arch_features():
        folder_count = random.randint(4,12)
        service_layer = random.choice([0,1])
        architecture_depth = random.randint(1,4)
        return folder_count, service_layer, architecture_depth        

def calculate_risk_score(team_size,deadline_weeks,total_endpoints,relationships,total_tables,expected_users_scale,service_layer,architecture_depth):
            risk = 0.3
            if team_size <= 2:
                risk += 0.15
            if deadline_weeks <= 4:
                risk += 0.20
            if total_endpoints > 30:
                risk += 0.15
            avg_end_points_per_dev = total_endpoints / team_size
            if avg_end_points_per_dev > 12:
                risk += 0.15
            
            relationship_ratio = relationships / total_tables
            if relationship_ratio > 0.8:
                risk += 0.10
            
            if expected_users_scale >= 3:
                risk += 0.10
            
            if service_layer == 1:
                risk -= 0.10

            if architecture_depth >= 4:
                risk += 0.05
            
            risk += random.uniform(-0.05, 0.05)
            risk  = max(0, min(1, risk))
            return risk

def generate_dataset():
    rows = []
    for i in range (num_projects):
        team_size, deadline_weeks, expected_users_scale = generate_idea_features()

        total_endpoints, auth_ratio, crud_score = generate_api_features()

        total_tables, avg_columns, relationships = generate_database_features()

        folder_count, service_layer, architecture_depth = generate_arch_features()

        risk_score = calculate_risk_score(team_size, deadline_weeks, total_endpoints,relationships, total_tables, expected_users_scale, service_layer, architecture_depth)

        row = [
    team_size,
    deadline_weeks,
    expected_users_scale,
    total_endpoints,
    auth_ratio,
    crud_score,
    total_tables,
    avg_columns,
    relationships,
    folder_count,
    service_layer,
    architecture_depth,
    risk_score
    ]
        rows.append(row)

    columns = [
    "team_size",
    "deadline_weeks",
    "expected_users_scale",
    "total_endpoints",
    "auth_ratio",
    "crud_score",
    "total_tables",
    "avg_columns",
    "relationships",
    "folder_count",
    "service_layer",
    "architecture_depth",
    "risk_score"
]
    df = pd.DataFrame(rows, columns=columns)
    return df

from pathlib import Path


df = generate_dataset()
output_path = Path("data/raw/project_risk_dataset.csv")
df.to_csv(output_path, index=False)