#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
临床数据生成器配置文件
Clinical Data Generator Configuration

这个文件包含了各种临床场景的配置示例，
展示了如何设置不同的数据类型和统计约束。
"""

# 高血压研究配置
HYPERTENSION_STUDY_CONFIG = {
    'n_samples': 2000,
    'target_variable_config': {
        'type': 'continuous',
        'params': {
            'mean': 140.0,  # 收缩压均值
            'std': 20.0,    # 收缩压标准差
            'distribution': 'normal',
            'min_val': 90.0,
            'max_val': 220.0
        }
    },
    'feature_variables_config': [
        # 年龄
        {
            'name': 'age',
            'type': 'continuous',
            'params': {
                'mean': 58.0,
                'std': 12.0,
                'distribution': 'normal',
                'min_val': 25.0,
                'max_val': 85.0
            }
        },
        # 性别
        {
            'name': 'gender',
            'type': 'binary',
            'params': {
                'probability': 0.48  # 女性比例
            }
        },
        # BMI指数
        {
            'name': 'bmi',
            'type': 'continuous',
            'correlation_with_target': 0.35,  # 与血压的相关性
            'params': {
                'mean': 26.5,
                'std': 4.8,
                'distribution': 'normal',
                'min_val': 18.0,
                'max_val': 45.0
            }
        },
        # 吸烟状态
        {
            'name': 'smoking_status',
            'type': 'categorical',
            'params': {
                'categories': ['Never', 'Former', 'Current'],
                'probabilities': [0.65, 0.20, 0.15]
            }
        },
        # 教育水平
        {
            'name': 'education_level',
            'type': 'ordinal',
            'params': {
                'n_levels': 4,
                'labels': ['Primary', 'Secondary', 'High School', 'College+'],
                'probabilities': [0.15, 0.30, 0.35, 0.20]
            }
        },
        # 运动频率
        {
            'name': 'exercise_frequency',
            'type': 'ordinal',
            'params': {
                'n_levels': 5,
                'labels': ['Never', 'Rarely', 'Sometimes', 'Often', 'Daily'],
                'probabilities': [0.20, 0.25, 0.30, 0.15, 0.10]
            }
        },
        # 家族病史
        {
            'name': 'family_history',
            'type': 'binary',
            'params': {
                'probability': 0.45
            }
        },
        # 胆固醇水平
        {
            'name': 'cholesterol',
            'type': 'continuous',
            'correlation_with_target': 0.28,
            'params': {
                'mean': 200.0,
                'std': 40.0,
                'distribution': 'normal',
                'min_val': 120.0,
                'max_val': 350.0
            }
        },
        # 血糖水平
        {
            'name': 'glucose',
            'type': 'continuous',
            'correlation_with_target': 0.22,
            'params': {
                'mean': 95.0,
                'std': 15.0,
                'distribution': 'normal',
                'min_val': 70.0,
                'max_val': 140.0
            }
        }
    ],
    'statistical_constraints': {
        't_test_constraints': [
            # 性别差异的t检验
            {
                'group1_mean': 145.0,  # 男性血压均值
                'group2_mean': 135.0,  # 女性血压均值
                'target_t_value': 3.2,
                'target_p_value': 0.001,
                'pooled_std': 20.0
            },
            # 吸烟状态差异的t检验
            {
                'group1_mean': 150.0,  # 吸烟者血压均值
                'group2_mean': 138.0,  # 非吸烟者血压均值
                'target_t_value': 2.8,
                'target_p_value': 0.005,
                'pooled_std': 20.0
            }
        ],
        'correlation_constraints': [
            # 年龄与血压的相关性
            {
                'x_column': 'age',
                'y_column': 'target',
                'target_correlation': 0.42
            },
            # BMI与血压的相关性
            {
                'x_column': 'bmi',
                'y_column': 'target',
                'target_correlation': 0.35
            },
            # 胆固醇与血压的相关性
            {
                'x_column': 'cholesterol',
                'y_column': 'target',
                'target_correlation': 0.28
            }
        ]
    }
}

# 糖尿病研究配置
DIABETES_STUDY_CONFIG = {
    'n_samples': 1500,
    'target_variable_config': {
        'type': 'binary',  # 是否患有糖尿病
        'params': {
            'probability': 0.25  # 患病率25%
        }
    },
    'feature_variables_config': [
        # 年龄
        {
            'name': 'age',
            'type': 'continuous',
            'params': {
                'mean': 62.0,
                'std': 10.0,
                'distribution': 'normal',
                'min_val': 30.0,
                'max_val': 80.0
            }
        },
        # 性别
        {
            'name': 'gender',
            'type': 'binary',
            'params': {
                'probability': 0.52
            }
        },
        # 空腹血糖
        {
            'name': 'fasting_glucose',
            'type': 'continuous',
            'params': {
                'mean': 110.0,
                'std': 25.0,
                'distribution': 'lognormal',
                'min_val': 70.0,
                'max_val': 200.0
            }
        },
        # 糖化血红蛋白
        {
            'name': 'hba1c',
            'type': 'continuous',
            'params': {
                'mean': 6.8,
                'std': 1.2,
                'distribution': 'normal',
                'min_val': 4.0,
                'max_val': 12.0
            }
        },
        # 胰岛素抵抗指数
        {
            'name': 'homa_ir',
            'type': 'continuous',
            'params': {
                'mean': 3.5,
                'std': 2.0,
                'distribution': 'gamma',
                'min_val': 0.5,
                'max_val': 15.0
            }
        },
        # 并发症数量
        {
            'name': 'complications',
            'type': 'ordinal',
            'params': {
                'n_levels': 4,
                'labels': ['None', 'Mild', 'Moderate', 'Severe'],
                'probabilities': [0.40, 0.30, 0.20, 0.10]
            }
        }
    ],
    'statistical_constraints': {
        'correlation_constraints': [
            # 年龄与血糖的相关性
            {
                'x_column': 'age',
                'y_column': 'fasting_glucose',
                'target_correlation': 0.38
            },
            # 血糖与糖化血红蛋白的相关性
            {
                'x_column': 'fasting_glucose',
                'y_column': 'hba1c',
                'target_correlation': 0.75
            }
        ]
    }
}

# 心血管疾病研究配置
CARDIOVASCULAR_STUDY_CONFIG = {
    'n_samples': 3000,
    'target_variable_config': {
        'type': 'categorical',  # 心血管事件类型
        'params': {
            'categories': ['None', 'MI', 'Stroke', 'Heart_Failure'],
            'probabilities': [0.70, 0.15, 0.10, 0.05]
        }
    },
    'feature_variables_config': [
        # 年龄
        {
            'name': 'age',
            'type': 'continuous',
            'params': {
                'mean': 65.0,
                'std': 12.0,
                'distribution': 'normal',
                'min_val': 40.0,
                'max_val': 90.0
            }
        },
        # 性别
        {
            'name': 'gender',
            'type': 'binary',
            'params': {
                'probability': 0.55
            }
        },
        # 收缩压
        {
            'name': 'systolic_bp',
            'type': 'continuous',
            'params': {
                'mean': 135.0,
                'std': 18.0,
                'distribution': 'normal',
                'min_val': 90.0,
                'max_val': 200.0
            }
        },
        # 舒张压
        {
            'name': 'diastolic_bp',
            'type': 'continuous',
            'params': {
                'mean': 85.0,
                'std': 10.0,
                'distribution': 'normal',
                'min_val': 60.0,
                'max_val': 120.0
            }
        },
        # 心率
        {
            'name': 'heart_rate',
            'type': 'continuous',
            'params': {
                'mean': 72.0,
                'std': 12.0,
                'distribution': 'normal',
                'min_val': 50.0,
                'max_val': 120.0
            }
        },
        # 心电图异常
        {
            'name': 'ecg_abnormal',
            'type': 'binary',
            'params': {
                'probability': 0.30
            }
        },
        # 既往病史
        {
            'name': 'medical_history',
            'type': 'categorical',
            'params': {
                'categories': ['None', 'Hypertension', 'Diabetes', 'Both'],
                'probabilities': [0.40, 0.30, 0.20, 0.10]
            }
        }
    ],
    'statistical_constraints': {
        't_test_constraints': [
            # 年龄与心血管事件的关系
            {
                'group1_mean': 70.0,  # 有事件组年龄均值
                'group2_mean': 62.0,  # 无事件组年龄均值
                'target_t_value': 4.1,
                'target_p_value': 0.0001,
                'pooled_std': 12.0
            }
        ],
        'correlation_constraints': [
            # 收缩压与舒张压的相关性
            {
                'x_column': 'systolic_bp',
                'y_column': 'diastolic_bp',
                'target_correlation': 0.65
            }
        ]
    }
}

# 药物临床试验配置
DRUG_TRIAL_CONFIG = {
    'n_samples': 800,
    'target_variable_config': {
        'type': 'continuous',  # 治疗效果评分
        'params': {
            'mean': 65.0,
            'std': 15.0,
            'distribution': 'normal',
            'min_val': 0.0,
            'max_val': 100.0
        }
    },
    'feature_variables_config': [
        # 治疗组
        {
            'name': 'treatment_group',
            'type': 'categorical',
            'params': {
                'categories': ['Placebo', 'Low_Dose', 'High_Dose'],
                'probabilities': [0.33, 0.33, 0.34]
            }
        },
        # 基线评分
        {
            'name': 'baseline_score',
            'type': 'continuous',
            'correlation_with_target': 0.45,
            'params': {
                'mean': 45.0,
                'std': 12.0,
                'distribution': 'normal',
                'min_val': 20.0,
                'max_val': 80.0
            }
        },
        # 年龄
        {
            'name': 'age',
            'type': 'continuous',
            'params': {
                'mean': 58.0,
                'std': 10.0,
                'distribution': 'normal',
                'min_val': 35.0,
                'max_val': 75.0
            }
        },
        # 性别
        {
            'name': 'gender',
            'type': 'binary',
            'params': {
                'probability': 0.48
            }
        },
        # 治疗依从性
        {
            'name': 'compliance',
            'type': 'continuous',
            'params': {
                'mean': 85.0,
                'std': 15.0,
                'distribution': 'normal',
                'min_val': 50.0,
                'max_val': 100.0
            }
        }
    ],
    'statistical_constraints': {
        't_test_constraints': [
            # 安慰剂组 vs 低剂量组
            {
                'group1_mean': 55.0,  # 安慰剂组
                'group2_mean': 68.0,  # 低剂量组
                'target_t_value': 3.5,
                'target_p_value': 0.0005,
                'pooled_std': 15.0
            },
            # 安慰剂组 vs 高剂量组
            {
                'group1_mean': 55.0,  # 安慰剂组
                'group2_mean': 72.0,  # 高剂量组
                'target_t_value': 4.2,
                'target_p_value': 0.0001,
                'pooled_std': 15.0
            }
        ]
    }
}

# 配置选择器
STUDY_CONFIGS = {
    'hypertension': HYPERTENSION_STUDY_CONFIG,
    'diabetes': DIABETES_STUDY_CONFIG,
    'cardiovascular': CARDIOVASCULAR_STUDY_CONFIG,
    'drug_trial': DRUG_TRIAL_CONFIG
}

def get_study_config(study_name: str):
    """获取指定研究的配置"""
    if study_name not in STUDY_CONFIGS:
        raise ValueError(f"未知的研究类型: {study_name}. 可用类型: {list(STUDY_CONFIGS.keys())}")
    return STUDY_CONFIGS[study_name]

def list_available_studies():
    """列出所有可用的研究配置"""
    return list(STUDY_CONFIGS.keys())
