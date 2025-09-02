#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
临床数据生成器使用示例
Example Usage of Clinical Data Generator

这个文件展示了如何使用临床数据生成器来生成各种类型的模拟数据。
"""

from clinical_generator import ClinicalDataGenerator
from clinical_config import get_study_config, list_available_studies
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    """主函数：演示数据生成器的各种功能"""
    
    print("=== 临床模拟数据生成器演示 ===\n")
    
    # 1. 查看可用的研究配置
    print("可用的研究配置:")
    available_studies = list_available_studies()
    for i, study in enumerate(available_studies, 1):
        print(f"  {i}. {study}")
    print()
    
    # 2. 生成高血压研究数据
    print("正在生成高血压研究数据...")
    generator = ClinicalDataGenerator(random_seed=42)
    
    try:
        hypertension_config = get_study_config('hypertension')
        hypertension_data = generator.generate_clinical_dataset(
            hypertension_config['n_samples'],
            hypertension_config['target_variable_config'],
            hypertension_config['feature_variables_config'],
            hypertension_config['statistical_constraints']
        )
        
        print(f"✓ 成功生成高血压研究数据，样本数: {len(hypertension_data)}")
        print(f"  数据形状: {hypertension_data.shape}")
        print(f"  变量列表: {list(hypertension_data.columns)}")
        
        # 显示数据基本信息
        print("\n数据前5行:")
        print(hypertension_data.head())
        
        print("\n数据统计信息:")
        print(hypertension_data.describe())
        
        # 验证统计约束
        print("\n验证统计约束...")
        verification_results = generator.verify_statistical_constraints(
            hypertension_data, hypertension_config['statistical_constraints']
        )
        
        for constraint_name, result in verification_results.items():
            print(f"\n{constraint_name}:")
            for key, value in result.items():
                if isinstance(value, float):
                    print(f"  {key}: {value:.4f}")
                else:
                    print(f"  {key}: {value}")
        
        # 保存数据
        hypertension_data.to_csv('hypertension_study_data.csv', index=False)
        print("\n✓ 高血压研究数据已保存到 'hypertension_study_data.csv'")
        
    except Exception as e:
        print(f"✗ 生成高血压研究数据时出错: {e}")
    
    # 3. 生成糖尿病研究数据
    print("\n" + "="*50)
    print("正在生成糖尿病研究数据...")
    
    try:
        diabetes_config = get_study_config('diabetes')
        diabetes_data = generator.generate_clinical_dataset(
            diabetes_config['n_samples'],
            diabetes_config['target_variable_config'],
            diabetes_config['feature_variables_config'],
            diabetes_config['statistical_constraints']
        )
        
        print(f"✓ 成功生成糖尿病研究数据，样本数: {len(diabetes_data)}")
        print(f"  数据形状: {diabetes_data.shape}")
        print(f"  变量列表: {list(diabetes_data.columns)}")
        
        # 显示数据基本信息
        print("\n数据前5行:")
        print(diabetes_data.head())
        
        print("\n目标变量分布:")
        target_counts = diabetes_data['target'].value_counts()
        print(target_counts)
        
        # 保存数据
        diabetes_data.to_csv('diabetes_study_data.csv', index=False)
        print("\n✓ 糖尿病研究数据已保存到 'diabetes_study_data.csv'")
        
    except Exception as e:
        print(f"✗ 生成糖尿病研究数据时出错: {e}")
    
    # 4. 演示自定义数据生成
    print("\n" + "="*50)
    print("演示自定义数据生成...")
    
    try:
        # 创建一个简单的自定义配置
        custom_config = {
            'n_samples': 500,
            'target_variable_config': {
                'type': 'continuous',
                'params': {
                    'mean': 100.0,
                    'std': 10.0,
                    'distribution': 'normal',
                    'min_val': 80.0,
                    'max_val': 120.0
                }
            },
            'feature_variables_config': [
                {
                    'name': 'feature1',
                    'type': 'continuous',
                    'correlation_with_target': 0.6,
                    'params': {
                        'mean': 50.0,
                        'std': 8.0,
                        'distribution': 'normal',
                        'min_val': 30.0,
                        'max_val': 70.0
                    }
                },
                {
                    'name': 'feature2',
                    'type': 'binary',
                    'params': {
                        'probability': 0.3
                    }
                }
            ],
            'statistical_constraints': {
                'correlation_constraints': [
                    {
                        'x_column': 'feature1',
                        'y_column': 'target',
                        'target_correlation': 0.6
                    }
                ]
            }
        }
        
        custom_data = generator.generate_clinical_dataset(
            custom_config['n_samples'],
            custom_config['target_variable_config'],
            custom_config['feature_variables_config'],
            custom_config['statistical_constraints']
        )
        
        print(f"✓ 成功生成自定义数据，样本数: {len(custom_data)}")
        print(f"  数据形状: {custom_data.shape}")
        
        # 验证相关性
        actual_corr = custom_data['feature1'].corr(custom_data['target'])
        print(f"  目标相关性: 0.6")
        print(f"  实际相关性: {actual_corr:.4f}")
        print(f"  误差: {abs(actual_corr - 0.6):.4f}")
        
        # 保存数据
        custom_data.to_csv('custom_study_data.csv', index=False)
        print("\n✓ 自定义数据已保存到 'custom_study_data.csv'")
        
    except Exception as e:
        print(f"✗ 生成自定义数据时出错: {e}")
    
    print("\n" + "="*50)
    print("演示完成！所有生成的数据已保存到CSV文件中。")
    print("\n生成的文件:")
    print("  - hypertension_study_data.csv (高血压研究数据)")
    print("  - diabetes_study_data.csv (糖尿病研究数据)")
    print("  - custom_study_data.csv (自定义数据)")

if __name__ == "__main__":
    main()
