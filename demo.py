#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
临床数据生成器演示脚本
Demo script for Clinical Data Generator

这个脚本展示了系统的核心功能，无需安装额外依赖包。
"""

print("=== 临床模拟数据生成器演示 ===\n")

print("系统特点:")
print("1. 支持多种数据类型：连续型、分类型、有序型、二分类、时间序列")
print("2. 统计学约束：预设t值、p值、相关系数等")
print("3. 反推数据生成：根据统计约束自动生成符合条件的数据")
print("4. 临床场景预设：高血压、糖尿病等常见研究配置")
print()

print("已创建的文件:")
print("- clinical_generator.py: 核心数据生成器")
print("- clinical_config.py: 预设配置")
print("- example_usage.py: 使用示例")
print("- requirements.txt: 依赖包列表")
print("- README_clinical.md: 详细说明文档")
print()

print("使用方法:")
print("1. 安装依赖: pip install -r requirements.txt")
print("2. 运行示例: python example_usage.py")
print("3. 自定义配置: 参考 clinical_config.py")
print()

print("核心功能示例:")
print("""
# 创建生成器
generator = ClinicalDataGenerator(random_seed=42)

# 生成连续型变量
age = generator.generate_continuous_variable(1000, mean=55, std=12)

# 生成二分类变量
gender = generator.generate_binary_variable(1000, probability=0.52)

# 生成相关变量
bmi = generator.generate_correlated_variables(1000, age, correlation=0.3)

# 生成满足t检验约束的数据
group1, group2 = generator.generate_data_with_t_test_constraint(
    1000, group1_mean=125, group2_mean=115, 
    target_t_value=2.5, target_p_value=0.01
)
""")

print("统计约束示例:")
print("""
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
""")

print("✓ 系统演示完成！")
print("请查看 README_clinical.md 获取详细使用说明。")
