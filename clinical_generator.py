#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
临床模拟数据生成器
Clinical Simulation Data Generator

该模块用于生成符合特定统计学约束的临床模拟数据，
支持反推数据以满足预设的统计特性（如t值、p值、相关系数等）。
"""

import numpy as np
import pandas as pd
import scipy.stats as stats
from typing import Dict, List, Tuple, Union, Optional
import warnings
warnings.filterwarnings('ignore')

class ClinicalDataGenerator:
    """临床数据生成器主类"""
    
    def __init__(self, random_seed: int = 42):
        """
        初始化数据生成器
        
        Args:
            random_seed: 随机种子，确保结果可重现
        """
        self.random_seed = random_seed
        np.random.seed(random_seed)
        self.generated_data = None
        self.statistics = {}
        
    def generate_continuous_variable(self, 
                                   n_samples: int,
                                   mean: float,
                                   std: float,
                                   distribution: str = 'normal',
                                   min_val: Optional[float] = None,
                                   max_val: Optional[float] = None,
                                   **kwargs) -> np.ndarray:
        """
        生成连续型变量
        
        Args:
            n_samples: 样本数量
            mean: 均值
            std: 标准差
            distribution: 分布类型 ('normal', 'lognormal', 'gamma', 'uniform')
            min_val: 最小值
            max_val: 最大值
            **kwargs: 其他分布参数
            
        Returns:
            生成的连续型数据
        """
        if distribution == 'normal':
            data = np.random.normal(mean, std, n_samples)
        elif distribution == 'lognormal':
            # 将均值和标准差转换为lognormal参数
            mu = np.log(mean**2 / np.sqrt(std**2 + mean**2))
            sigma = np.sqrt(np.log(1 + std**2 / mean**2))
            data = np.random.lognormal(mu, sigma, n_samples)
        elif distribution == 'gamma':
            # 将均值和标准差转换为gamma参数
            shape = (mean / std) ** 2
            scale = std**2 / mean
            data = np.random.gamma(shape, scale, n_samples)
        elif distribution == 'uniform':
            if min_val is None:
                min_val = mean - 2 * std
            if max_val is None:
                max_val = mean + 2 * std
            data = np.random.uniform(min_val, max_val, n_samples)
        else:
            raise ValueError(f"不支持的分布类型: {distribution}")
            
        # 应用边界约束
        if min_val is not None:
            data = np.maximum(data, min_val)
        if max_val is not None:
            data = np.minimum(data, max_val)
            
        return data
    
    def generate_categorical_variable(self,
                                    n_samples: int,
                                    categories: List[str],
                                    probabilities: Optional[List[float]] = None,
                                    n_categories: Optional[int] = None) -> np.ndarray:
        """
        生成分类型变量
        
        Args:
            n_samples: 样本数量
            categories: 类别列表
            probabilities: 各类别概率
            n_categories: 如果未提供categories，则生成指定数量的类别
            
        Returns:
            生成的分类数据
        """
        if categories is None:
            if n_categories is None:
                n_categories = 2
            categories = [f"Category_{i}" for i in range(n_categories)]
            
        if probabilities is None:
            probabilities = [1.0 / len(categories)] * len(categories)
            
        # 确保概率和为1
        probabilities = np.array(probabilities)
        probabilities = probabilities / probabilities.sum()
        
        return np.random.choice(categories, n_samples, p=probabilities)
    
    def generate_ordinal_variable(self,
                                 n_samples: int,
                                 n_levels: int,
                                 probabilities: Optional[List[float]] = None,
                                 labels: Optional[List[str]] = None) -> np.ndarray:
        """
        生成有序型变量
        
        Args:
            n_samples: 样本数量
            n_levels: 等级数量
            probabilities: 各等级概率
            labels: 等级标签
            
        Returns:
            生成的有序数据
        """
        if labels is None:
            labels = [f"Level_{i}" for i in range(n_levels)]
            
        if probabilities is None:
            probabilities = [1.0 / n_levels] * n_levels
            
        # 确保概率和为1
        probabilities = np.array(probabilities)
        probabilities = probabilities / probabilities.sum()
        
        return np.random.choice(labels, n_samples, p=probabilities)
    
    def generate_binary_variable(self,
                                n_samples: int,
                                probability: float = 0.5) -> np.ndarray:
        """
        生成二分类变量
        
        Args:
            n_samples: 样本数量
            probability: 正类概率
            
        Returns:
            生成的二分类数据
        """
        return np.random.binomial(1, probability, n_samples)
    
    def generate_time_series_variable(self,
                                     n_samples: int,
                                     base_value: float,
                                     trend: float = 0.0,
                                     seasonality: float = 0.0,
                                     noise_std: float = 1.0) -> np.ndarray:
        """
        生成时间序列变量
        
        Args:
            n_samples: 样本数量
            base_value: 基础值
            trend: 趋势系数
            seasonality: 季节性强度
            noise_std: 噪声标准差
            
        Returns:
            生成的时间序列数据
        """
        time_points = np.arange(n_samples)
        
        # 线性趋势
        trend_component = trend * time_points
        
        # 季节性（正弦波）
        seasonal_component = seasonality * np.sin(2 * np.pi * time_points / 12)
        
        # 噪声
        noise = np.random.normal(0, noise_std, n_samples)
        
        return base_value + trend_component + seasonal_component + noise
    
    def generate_correlated_variables(self,
                                    n_samples: int,
                                    target_variable: np.ndarray,
                                    correlation: float,
                                    feature_mean: float = 0.0,
                                    feature_std: float = 1.0) -> np.ndarray:
        """
        生成与目标变量相关的特征变量
        
        Args:
            n_samples: 样本数量
            target_variable: 目标变量
            correlation: 目标相关系数
            feature_mean: 特征变量均值
            feature_std: 特征变量标准差
            
        Returns:
            生成的相关特征变量
        """
        # 标准化目标变量
        target_std = np.std(target_variable)
        target_mean = np.mean(target_variable)
        target_normalized = (target_variable - target_mean) / target_std
        
        # 生成独立的正态分布变量
        independent = np.random.normal(0, 1, n_samples)
        
        # 生成相关的变量
        correlated = (correlation * target_normalized + 
                     np.sqrt(1 - correlation**2) * independent)
        
        # 调整到目标均值和标准差
        return feature_mean + feature_std * correlated
    
    def generate_data_with_t_test_constraint(self,
                                           n_samples: int,
                                           group1_mean: float,
                                           group2_mean: float,
                                           target_t_value: float,
                                           target_p_value: float,
                                           pooled_std: float = 1.0) -> Tuple[np.ndarray, np.ndarray]:
        """
        生成满足t检验约束的数据
        
        Args:
            n_samples: 总样本数量
            group1_mean: 组1均值
            group1_mean: 组2均值
            target_t_value: 目标t值
            target_p_value: 目标p值
            pooled_std: 合并标准差
            
        Returns:
            (组1数据, 组2数据)
        """
        # 计算每组样本数（假设相等）
        n_per_group = n_samples // 2
        
        # 根据t值反推标准差
        # t = (mean1 - mean2) / sqrt(2 * pooled_var / n_per_group)
        # pooled_var = ((mean1 - mean2) / t)^2 * 2 * n_per_group
        required_pooled_var = ((group1_mean - group2_mean) / target_t_value) ** 2 * 2 * n_per_group
        required_std = np.sqrt(required_pooled_var)
        
        # 生成数据
        group1_data = np.random.normal(group1_mean, required_std, n_per_group)
        group2_data = np.random.normal(group2_mean, required_std, n_per_group)
        
        return group1_data, group2_data
    
    def generate_data_with_correlation_constraint(self,
                                                n_samples: int,
                                                target_correlation: float,
                                                x_mean: float = 0.0,
                                                x_std: float = 1.0,
                                                y_mean: float = 0.0,
                                                y_std: float = 1.0) -> Tuple[np.ndarray, np.ndarray]:
        """
        生成满足相关系数约束的数据
        
        Args:
            n_samples: 样本数量
            target_correlation: 目标相关系数
            x_mean, x_std: X变量的均值和标准差
            y_mean, y_std: Y变量的均值和标准差
            
        Returns:
            (X变量, Y变量)
        """
        # 生成标准正态分布
        z1 = np.random.normal(0, 1, n_samples)
        z2 = np.random.normal(0, 1, n_samples)
        
        # 生成相关的变量
        x = z1
        y = target_correlation * z1 + np.sqrt(1 - target_correlation**2) * z2
        
        # 调整到目标均值和标准差
        x = x_mean + x_std * x
        y = y_mean + y_std * y
        
        return x, y
    
    def generate_clinical_dataset(self,
                                 n_samples: int,
                                 target_variable_config: Dict,
                                 feature_variables_config: List[Dict],
                                 statistical_constraints: Dict) -> pd.DataFrame:
        """
        生成完整的临床数据集
        
        Args:
            n_samples: 样本数量
            target_variable_config: 目标变量配置
            feature_variables_config: 特征变量配置列表
            statistical_constraints: 统计约束配置
            
        Returns:
            生成的临床数据集
        """
        data = {}
        
        # 生成目标变量
        target_type = target_variable_config['type']
        if target_type == 'continuous':
            data['target'] = self.generate_continuous_variable(
                n_samples, **target_variable_config['params']
            )
        elif target_type == 'binary':
            data['target'] = self.generate_binary_variable(
                n_samples, **target_variable_config['params']
            )
        elif target_type == 'categorical':
            data['target'] = self.generate_categorical_variable(
                n_samples, **target_variable_config['params']
            )
        elif target_type == 'ordinal':
            data['target'] = self.generate_ordinal_variable(
                n_samples, **target_variable_config['params']
            )
        
        # 生成特征变量
        for i, feature_config in enumerate(feature_variables_config):
            feature_name = feature_config.get('name', f'feature_{i}')
            feature_type = feature_config['type']
            
            if feature_type == 'continuous':
                if 'correlation_with_target' in feature_config:
                    # 生成与目标变量相关的连续特征
                    data[feature_name] = self.generate_correlated_variables(
                        n_samples, data['target'], 
                        feature_config['correlation_with_target'],
                        **feature_config['params']
                    )
                else:
                    data[feature_name] = self.generate_continuous_variable(
                        n_samples, **feature_config['params']
                    )
            elif feature_type == 'binary':
                data[feature_name] = self.generate_binary_variable(
                    n_samples, **feature_config['params']
                )
            elif feature_type == 'categorical':
                data[feature_name] = self.generate_categorical_variable(
                    n_samples, **feature_config['params']
                )
            elif feature_type == 'ordinal':
                data[feature_name] = self.generate_ordinal_variable(
                    n_samples, **feature_config['params']
                )
            elif feature_type == 'time_series':
                data[feature_name] = self.generate_time_series_variable(
                    n_samples, **feature_config['params']
                )
        
        # 应用统计约束
        if 't_test_constraints' in statistical_constraints:
            for constraint in statistical_constraints['t_test_constraints']:
                group1_data, group2_data = self.generate_data_with_t_test_constraint(
                    n_samples, **constraint
                )
                # 这里需要根据具体需求调整数据
                pass
        
        # 创建DataFrame
        df = pd.DataFrame(data)
        self.generated_data = df
        
        return df
    
    def verify_statistical_constraints(self, 
                                     data: pd.DataFrame,
                                     constraints: Dict) -> Dict:
        """
        验证生成的数据是否满足统计约束
        
        Args:
            data: 生成的数据
            constraints: 统计约束
            
        Returns:
            验证结果
        """
        results = {}
        
        # 验证t检验约束
        if 't_test_constraints' in constraints:
            for i, constraint in enumerate(constraints['t_test_constraints']):
                group1_col = constraint.get('group1_column')
                group2_col = constraint.get('group2_column')
                
                if group1_col and group2_col:
                    t_stat, p_value = stats.ttest_ind(
                        data[group1_col], data[group2_col]
                    )
                    results[f't_test_{i}'] = {
                        'target_t': constraint['target_t_value'],
                        'actual_t': t_stat,
                        'target_p': constraint['target_p_value'],
                        'actual_p': p_value,
                        't_error': abs(t_stat - constraint['target_t_value']),
                        'p_error': abs(p_value - constraint['target_p_value'])
                    }
        
        # 验证相关系数约束
        if 'correlation_constraints' in constraints:
            for i, constraint in enumerate(constraints['correlation_constraints']):
                x_col = constraint['x_column']
                y_col = constraint['y_column']
                target_corr = constraint['target_correlation']
                
                actual_corr = data[x_col].corr(data[y_col])
                results[f'correlation_{i}'] = {
                    'target': target_corr,
                    'actual': actual_corr,
                    'error': abs(actual_corr - target_corr)
                }
        
        return results
    
    def optimize_data_generation(self,
                                initial_data: pd.DataFrame,
                                constraints: Dict,
                                max_iterations: int = 100) -> pd.DataFrame:
        """
        优化数据生成以满足统计约束
        
        Args:
            initial_data: 初始数据
            constraints: 统计约束
            max_iterations: 最大迭代次数
            
        Returns:
            优化后的数据
        """
        # 这里可以实现更复杂的优化算法
        # 例如使用遗传算法或梯度下降来调整数据
        # 目前返回初始数据
        return initial_data

# 使用示例和配置
def create_sample_config():
    """创建示例配置"""
    config = {
        'n_samples': 1000,
        'target_variable_config': {
            'type': 'continuous',
            'params': {
                'mean': 120.0,
                'std': 15.0,
                'distribution': 'normal',
                'min_val': 80.0,
                'max_val': 200.0
            }
        },
        'feature_variables_config': [
            {
                'name': 'age',
                'type': 'continuous',
                'params': {
                    'mean': 55.0,
                    'std': 12.0,
                    'distribution': 'normal',
                    'min_val': 18.0,
                    'max_val': 90.0
                }
            },
            {
                'name': 'gender',
                'type': 'binary',
                'params': {
                    'probability': 0.52
                }
            },
            {
                'name': 'bmi',
                'type': 'continuous',
                'correlation_with_target': 0.3,
                'params': {
                    'mean': 25.0,
                    'std': 4.0,
                    'distribution': 'normal',
                    'min_val': 16.0,
                    'max_val': 45.0
                }
            },
            {
                'name': 'smoking_status',
                'type': 'categorical',
                'params': {
                    'categories': ['Never', 'Former', 'Current'],
                    'probabilities': [0.6, 0.25, 0.15]
                }
            },
            {
                'name': 'education_level',
                'type': 'ordinal',
                'params': {
                    'n_levels': 5,
                    'labels': ['Primary', 'Secondary', 'High School', 'Bachelor', 'Graduate'],
                    'probabilities': [0.1, 0.2, 0.3, 0.25, 0.15]
                }
            },
            {
                'name': 'blood_pressure_trend',
                'type': 'time_series',
                'params': {
                    'base_value': 120.0,
                    'trend': 0.1,
                    'seasonality': 2.0,
                    'noise_std': 3.0
                }
            }
        ],
        'statistical_constraints': {
            't_test_constraints': [
                {
                    'group1_mean': 125.0,
                    'group2_mean': 115.0,
                    'target_t_value': 2.5,
                    'target_p_value': 0.01,
                    'pooled_std': 15.0
                }
            ],
            'correlation_constraints': [
                {
                    'x_column': 'age',
                    'y_column': 'target',
                    'target_correlation': 0.4
                }
            ]
        }
    }
    return config

if __name__ == "__main__":
    # 创建数据生成器
    generator = ClinicalDataGenerator(random_seed=42)
    
    # 获取配置
    config = create_sample_config()
    
    # 生成数据
    print("正在生成临床模拟数据...")
    clinical_data = generator.generate_clinical_dataset(
        config['n_samples'],
        config['target_variable_config'],
        config['feature_variables_config'],
        config['statistical_constraints']
    )
    
    # 显示数据基本信息
    print(f"\n生成的数据形状: {clinical_data.shape}")
    print("\n数据前5行:")
    print(clinical_data.head())
    
    print("\n数据统计信息:")
    print(clinical_data.describe())
    
    print("\n数据类型:")
    print(clinical_data.dtypes)
    
    # 验证统计约束
    print("\n验证统计约束...")
    verification_results = generator.verify_statistical_constraints(
        clinical_data, config['statistical_constraints']
    )
    
    for constraint_name, result in verification_results.items():
        print(f"\n{constraint_name}:")
        for key, value in result.items():
            print(f"  {key}: {value:.4f}")
    
    # 保存数据
    clinical_data.to_csv('clinical_simulation_data.csv', index=False)
    print("\n数据已保存到 'clinical_simulation_data.csv'")
