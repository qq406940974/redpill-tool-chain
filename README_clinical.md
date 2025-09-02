# 临床模拟数据生成器

## 概述

这是一个专门用于生成临床模拟数据的Python系统，具有以下特点：

1. **多种数据类型支持**：连续型、分类型、有序型、二分类、时间序列等
2. **统计学约束**：支持预设t值、p值、相关系数等统计特性
3. **反推数据生成**：根据统计约束自动生成符合条件的数据
4. **临床场景预设**：包含高血压、糖尿病等常见临床研究配置

## 主要功能

### 数据类型支持

- **连续型变量**：正态分布、对数正态分布、伽马分布、均匀分布
- **分类型变量**：多分类、二分类
- **有序型变量**：等级变量
- **时间序列变量**：趋势、季节性、噪声

### 统计约束

- **t检验约束**：预设组间差异的t值和p值
- **相关性约束**：预设变量间的相关系数
- **分布约束**：预设均值和标准差

## 文件结构

```
├── clinical_generator.py    # 核心数据生成器
├── clinical_config.py       # 预设配置
├── example_usage.py         # 使用示例
└── README_clinical.md       # 说明文档
```

## 安装依赖

```bash
pip install numpy pandas scipy matplotlib seaborn
```

## 快速开始

### 1. 基本使用

```python
from clinical_generator import ClinicalDataGenerator

# 创建生成器
generator = ClinicalDataGenerator(random_seed=42)

# 生成简单数据
data = generator.generate_continuous_variable(1000, mean=120, std=15)
```

### 2. 使用预设配置

```python
from clinical_config import get_study_config

# 获取高血压研究配置
config = get_study_config('hypertension')

# 生成完整数据集
data = generator.generate_clinical_dataset(
    config['n_samples'],
    config['target_variable_config'],
    config['feature_variables_config'],
    config['statistical_constraints']
)
```

### 3. 自定义配置

```python
custom_config = {
    'n_samples': 500,
    'target_variable_config': {
        'type': 'continuous',
        'params': {
            'mean': 100.0,
            'std': 10.0,
            'distribution': 'normal'
        }
    },
    'feature_variables_config': [
        {
            'name': 'age',
            'type': 'continuous',
            'params': {
                'mean': 50.0,
                'std': 10.0
            }
        }
    ]
}
```

## 配置说明

### 目标变量配置

```python
target_variable_config = {
    'type': 'continuous',  # 或 'binary', 'categorical', 'ordinal'
    'params': {
        'mean': 120.0,     # 均值
        'std': 15.0,       # 标准差
        'distribution': 'normal',  # 分布类型
        'min_val': 80.0,   # 最小值
        'max_val': 200.0   # 最大值
    }
}
```

### 特征变量配置

```python
feature_variables_config = [
    {
        'name': 'age',
        'type': 'continuous',
        'correlation_with_target': 0.4,  # 与目标变量的相关性
        'params': {
            'mean': 55.0,
            'std': 12.0
        }
    }
]
```

### 统计约束配置

```python
statistical_constraints = {
    't_test_constraints': [
        {
            'group1_mean': 125.0,
            'group2_mean': 115.0,
            'target_t_value': 2.5,
            'target_p_value': 0.01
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
```

## 运行示例

```bash
python example_usage.py
```

这将生成三个CSV文件：
- `hypertension_study_data.csv` - 高血压研究数据
- `diabetes_study_data.csv` - 糖尿病研究数据  
- `custom_study_data.csv` - 自定义数据

## 高级功能

### 1. 时间序列生成

```python
time_series = generator.generate_time_series_variable(
    n_samples=1000,
    base_value=120.0,
    trend=0.1,        # 趋势系数
    seasonality=2.0,  # 季节性强度
    noise_std=3.0     # 噪声标准差
)
```

### 2. 相关变量生成

```python
correlated_feature = generator.generate_correlated_variables(
    n_samples=1000,
    target_variable=target,
    correlation=0.6,
    feature_mean=50.0,
    feature_std=8.0
)
```

### 3. 统计约束验证

```python
verification_results = generator.verify_statistical_constraints(
    data, constraints
)
```

## 注意事项

1. **随机种子**：设置随机种子确保结果可重现
2. **样本量**：样本量越大，生成的统计特性越接近预设值
3. **约束冲突**：某些统计约束可能相互冲突，需要仔细设计
4. **数据质量**：生成的数据仅用于模拟，不应替代真实临床数据

## 扩展开发

系统设计为模块化结构，可以轻松扩展：

1. 添加新的分布类型
2. 实现新的统计约束
3. 添加数据验证规则
4. 集成机器学习模型

## 许可证

本项目仅供学习和研究使用。
