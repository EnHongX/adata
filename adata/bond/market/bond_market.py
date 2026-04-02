# -*- coding: utf-8 -*-
"""
@desc:
http://www.iwencai.com/unifiedwap/result?typed=1&preParams=&ts=1&f=1&qs=1&selfsectsn=&querytype=&searchfilter=&tid=stockpick&w=127093

@author: 1nchaos
@time:2023/4/5
@log: 
"""
from adata.bond.market.bond_market_baidu import BondMarketBaiDu
from adata.bond.market.bond_market_qq import BondMarketQQ
from adata.bond.market.bond_market_sina import BondMarketSina
from adata.bond.market.bond_market_east import BondMarketEast


class BondMarket(object):
    """bond 行情"""

    def __init__(self) -> None:
        super().__init__()
        self.sina = BondMarketSina()
        self.baidu_market = BondMarketBaiDu()
        self.qq_market = BondMarketQQ()
        self.east_market = BondMarketEast()

    def list_market_current(self, code_list=None):
        """
        获取多个可转债的最新行情信息
        :param code_list: 可转债代码
        :return: 当前最新的行情价格信息
        _MARKET_CURRENT_COLUMNS
        """
        return self.sina.list_market_current(code_list)
        
    def get_market(self, bond_code: str, start_date='1990-01-01', end_date=None, k_type=1, adjust_type: int = 1):
        """
        获取单个债券的历史行情
        :param bond_code: 债券代码
        :param start_date: 开始时间
        :param end_date: 结束日期
        :param k_type: k线类型：1.日；2.周；3.月 默认：1 日k
        :param adjust_type: k线复权类型：0.不复权；1.前复权；2.后复权 默认：1 前复权
        :return: k线行情数据
        """
        df = self.baidu_market.get_market(bond_code=bond_code, start_date=start_date, end_date=end_date,
                                          k_type=k_type, adjust_type=adjust_type)
        if df.empty:
            df = self.qq_market.get_market(bond_code=bond_code, start_date=start_date, end_date=end_date,
                                           k_type=k_type, adjust_type=adjust_type)
        if df.empty:
            df = self.east_market.get_market(bond_code=bond_code, start_date=start_date, end_date=end_date,
                                             k_type=k_type, adjust_type=adjust_type)
        return df
        
    def get_market_min(self, bond_code: str):
        """
        获取单个债券的今日分时行情
        :param bond_code: 债券代码
        :return: 当日分钟行情数据
        """
        df = self.qq_market.get_market_min(bond_code=bond_code)
        if df.empty:
            df = self.east_market.get_market_min(bond_code=bond_code)
        return df


if __name__ == '__main__':
    print(BondMarket().list_market_current())
    print(BondMarket().list_market_current(code_list=['110044']))
