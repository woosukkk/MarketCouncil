import yfinance as yf
import math
import os
import re
from datetime import datetime

import pandas as pd


from tools.company_lookup import TICKER_MAP, normalize_name, preset_ticker, resolve_ticker


# Yahoo dropped "Total Revenue" from annual statements in December 2026.
REVENUE_ROWS = ("Total Revenue", "Operating Revenue")


def format_number(value) -> str:
    if value is None:
        return "데이터 없음"

    try:
        number = float(value)
    except (TypeError, ValueError):
        return "데이터 없음"

    if not math.isfinite(number):
        return "데이터 없음"

    return f"{number:,.0f}"


def calculate_growth(current: float | None, previous: float | None) -> float | None:
    current_value, previous_value = _number(current), _number(previous)
    if current_value is None or previous_value is None or previous_value <= 0:
        return None
    return ((current_value - previous_value) / previous_value) * 100


def operating_income_change(current: float | None, previous: float | None) -> dict:
    current_value, previous_value = _number(current), _number(previous)
    if current_value is None or previous_value is None:
        return {"status": "확인 불가", "absolute_change": None, "growth_pct": None}
    delta = current_value - previous_value
    if current_value == previous_value:
        status = "변동 없음"
    elif current_value > 0 and previous_value <= 0:
        status = "흑자전환"
    elif current_value < 0 and previous_value >= 0:
        status = "적자전환"
    elif current_value == 0:
        status = "손익분기 전환"
    elif current_value < 0 and previous_value < 0:
        status = "적자축소" if delta > 0 else "적자확대"
    else:
        status = "증가" if delta > 0 else "감소"
    growth = calculate_growth(current_value, previous_value) if current_value >= 0 else None
    return {"status": status, "absolute_change": delta, "growth_pct": growth}



def calculate_margin(operating_income, revenue):
    if operating_income is None or revenue in (None, 0):
        return None

    return (operating_income / revenue) * 100


def format_percent(value) -> str:
    if value is None:
        return "데이터 없음"

    return f"{value:.1f}%"


def _number(value) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _statement_value(
    statement: pd.DataFrame,
    names: tuple[str, ...],
    column: object,
) -> float | None:
    if statement.empty or column not in statement.columns:
        return None
    for name in names:
        if name in statement.index:
            return _number(statement.loc[name, column])
    return None


def _get_market_cap(company: yf.Ticker) -> float | None:
    try:
        return _number(company.fast_info["market_cap"])
    except Exception as error:
        print(f"[시가총액 조회 실패] {error}")
        return None


def _get_currencies(company: yf.Ticker) -> tuple[str | None, str | None]:
    try:
        value = company.fast_info["currency"]
        price_currency = value if isinstance(value, str) and re.fullmatch(r"[A-Z]{3}", value) else None
    except Exception:
        price_currency = None
    try:
        value = company.get_info().get("financialCurrency")
        financial_currency = value if isinstance(value, str) and re.fullmatch(r"[A-Z]{3}", value) else None
    except Exception:
        financial_currency = None
    return price_currency, financial_currency


def _build_annual_history(
    financials: pd.DataFrame,
    cash_flow: pd.DataFrame,
    balance_sheet: pd.DataFrame,
) -> list[dict]:
    history: list[dict] = []
    if financials.empty:
        return history

    for column in financials.columns[:5]:
        revenue = _statement_value(
            financials,
            REVENUE_ROWS,
            column,
        )
        operating_income = _statement_value(
            financials,
            ("Operating Income",),
            column,
        )
        operating_margin = (
            operating_income / revenue
            if operating_income is not None and revenue not in (None, 0)
            else None
        )
        history.append({
            "period": str(column)[:10],
            "revenue": revenue,
            "operating_income": operating_income,
            "operating_margin": operating_margin,
            "net_income": _statement_value(
                financials,
                ("Net Income", "Net Income Common Stockholders"),
                column,
            ),
            "operating_cash_flow": _statement_value(
                cash_flow,
                ("Operating Cash Flow", "Total Cash From Operating Activities"),
                column,
            ),
            "capital_expenditure": _statement_value(
                cash_flow,
                ("Capital Expenditure", "Capital Expenditures"),
                column,
            ),
            "free_cash_flow": _statement_value(
                cash_flow,
                ("Free Cash Flow",),
                column,
            ),
            "total_debt": _statement_value(
                balance_sheet,
                ("Total Debt",),
                column,
            ),
            "stockholders_equity": _statement_value(
                balance_sheet,
                ("Stockholders Equity", "Total Stockholder Equity"),
                column,
            ),
            "shares_outstanding": _statement_value(
                balance_sheet,
                ("Ordinary Shares Number", "Share Issued"),
                column,
            ),
        })

    return history
    
def get_latest_price(
    ticker: yf.Ticker,
) -> tuple[float | None, str | None]:
    """
    최근 거래일의 종가와 날짜를 반환한다.

    반환 예시:
    (82400.0, "2026-07-14")

    가격을 조회하지 못하면:
    (None, None)
    """

    try:
        history = ticker.history(
            period="10d",
            interval="1d",
            auto_adjust=False,
        )

        if not history.empty and "Close" in history.columns:
            valid_close = history["Close"].dropna()

            if not valid_close.empty:
                latest_price = float(valid_close.iloc[-1])
                latest_date = valid_close.index[-1]

                if isinstance(latest_date, pd.Timestamp):
                    latest_date_text = latest_date.strftime("%Y-%m-%d")
                else:
                    latest_date_text = str(latest_date)[:10]

                if math.isfinite(latest_price):
                    return latest_price, latest_date_text

    except Exception as error:
        print(f"[주가 history 조회 실패] {error}")

    try:
        latest_price = float(ticker.fast_info["last_price"])

        if math.isfinite(latest_price):
            return latest_price, datetime.now().strftime("%Y-%m-%d")

    except Exception as error:
        print(f"[주가 fast_info 조회 실패] {error}")

    return None, None

def get_financial_data(company_name: str) -> dict:
    selected_ticker = os.getenv("MARKETCOUNCIL_TICKER")
    selected_company = os.getenv("MARKETCOUNCIL_COMPANY")
    if selected_ticker:
        if selected_company and normalize_name(selected_company) != normalize_name(company_name):
            raise ValueError("선택한 기업과 종목코드의 연결이 다릅니다. 기업을 다시 조회하고 선택하세요.")
        # Legacy environment overrides lack an owner name; reject a known mismatch.
        expected = preset_ticker(company_name)
        if not selected_company and expected and selected_ticker != expected:
            raise ValueError("이전 기업의 종목코드가 남아 있습니다. 기업을 다시 조회하고 선택하세요.")
    ticker_symbol = resolve_ticker(company_name, selected_ticker)

    company = yf.Ticker(ticker_symbol)
    current_price, price_date = get_latest_price(company)


    try:
        financials = company.financials
        cash_flow = company.cashflow
        balance_sheet = company.balance_sheet
    except Exception as error:
        raise RuntimeError(
            f"{company_name} 재무제표 조회에 실패했습니다: {error}"
        ) from error

    annual_history = _build_annual_history(
        financials,
        cash_flow,
        balance_sheet,
    )
    market_cap = _get_market_cap(company)
    price_currency, financial_currency = _get_currencies(company)

    current_revenue = None
    previous_revenue = None
    current_operating_income = None
    previous_operating_income = None

    if not financials.empty and len(financials.columns) >= 2:
        current_column = financials.columns[0]
        previous_column = financials.columns[1]

        current_revenue = _statement_value(financials, REVENUE_ROWS, current_column)
        previous_revenue = _statement_value(financials, REVENUE_ROWS, previous_column)

        if "Operating Income" in financials.index:
            current_operating_income = financials.loc[
                "Operating Income", current_column
            ]
            previous_operating_income = financials.loc[
                "Operating Income", previous_column
            ]

    revenue_growth = calculate_growth(
        current_revenue,
        previous_revenue,
    )

    income_change = operating_income_change(current_operating_income, previous_operating_income)
    operating_income_growth = income_change["growth_pct"]
    income_growth_text = format_percent(operating_income_growth)
    if operating_income_growth is None and income_change["absolute_change"] is not None:
        income_growth_text = f'{income_change["status"]} (절대 변화: {format_number(income_change["absolute_change"])})'


    current_operating_margin = calculate_margin(
        current_operating_income,
        current_revenue,
    )

    previous_operating_margin = calculate_margin(
        previous_operating_income,
        previous_revenue,
    )

    financial_facts = {
        "classification": "verified_fact",
        "price_currency": price_currency,
        "financial_currency": financial_currency,
        "ticker": ticker_symbol,
        "current_price": current_price,
        "price_date": price_date,
        "market_cap": market_cap,
        "annual_history": annual_history,
    }

    return {
        "ticker": ticker_symbol,
        "price_currency": price_currency,
        "financial_currency": financial_currency,
        "current_price": format_number(current_price),
        "price_date": price_date or "데이터 없음",

        "current_revenue": format_number(current_revenue),
        "previous_revenue": format_number(previous_revenue),
        "revenue_growth": format_percent(revenue_growth),

        "current_operating_income": format_number(
            current_operating_income
        ),
        "previous_operating_income": format_number(
            previous_operating_income
        ),
        "operating_income_growth": income_growth_text,
        "operating_income_change": income_change,

        "current_operating_margin": format_percent(
            current_operating_margin
        ),
        "previous_operating_margin": format_percent(
            previous_operating_margin
        ),
        "financial_facts": financial_facts,
    }
if __name__ == "__main__":
    print("[테스트 시작]")

    result = get_financial_data("삼성전자")

    print("[조회 완료]")

    for key, value in result.items():
        print(f"{key}: {value}")
