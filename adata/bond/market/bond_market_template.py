# -*- coding: utf-8 -*-
"""
@desc: readme
@author: 1nchaos
@time: 2024/05/05
@log: change log
"""


class BondMarketTemplate(object):
    """
    债券行情
    """
    _MARKET_CURRENT_COLUMNS = ['bond_code', 'bond_name', 'price', 'open', 'high', 'low', 'pre_close', 'change',
                               'change_pct', 'volume', 'amount', 'time']
    
    _MARKET_COLUMNS = ['trade_time', 'open', 'close', 'high', 'low', 'volume', 'amount', 'pre_close', 'change', 'change_pct', 'bond_code', 'trade_date']
    
    _MARKET_MIN_COLUMNS = ['time', 'price', 'volume', 'amount', 'bond_code']

    def list_market_current(self, code_list=None):
        """
        获取多个可转债的最新行情信息
        :param code_list: 可转债代码
        :return: 当前最新的行情价格信息
        _MARKET_CURRENT_COLUMNS
        """
        pass
        
    def get_market(self, bond_code: str, start_date='1990-01-01', end_date=None, k_type=1, adjust_type: int = 1):
        """
        获取单个债券的历史行情
        :param bond_code: 债券代码
        :param start_date: 开始时间
        :param end_date: 结束日期
        :param k_type: k线类型：1.日；2.周；3.月 默认：1 日k
        :param adjust_type: k线复权类型：0.不复权；1.前复权；2.后复权 默认：1 前复权
        :return: k线行情数据
        _MARKET_COLUMNS
        """
        pass
        
    def get_market_min(self, bond_code: str):
        """
        获取单个债券的今日分时行情
        :param bond_code: 债券代码
        :return: 当日分钟行情数据
        _MARKET_MIN_COLUMNS
        """
        pass
