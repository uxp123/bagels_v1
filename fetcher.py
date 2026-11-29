import yfinance as yf


def get_metrics(ticker):
  stock = yf.Ticker(ticker)
  information = stock.info

  if information.get('longName') is None:
    return None

  return {
      'Name'                      : information.get('longName', 'N/A'),
      'Stock Price'               : information.get('currentPrice', 'N/A'),
      'Trailing P/E'              : information.get('trailingPE', 'N/A'),
      'Forward P/E'               : information.get('forwardPE', 'N/A'),
      'Market Cap'                : information.get('marketCap', 'N/A'),
      'Price to Book'             : information.get('priceToBook', 'N/A'),
      'EV / EBITDA'               : information.get('enterpriseToEbitda', 'N/A'),
      # Margins
      'Gross Margin'              : information.get('grossMargins', 'N/A'),
      'Operating Margin'          : information.get('operatingMargins', 'N/A'),
      'Profit Margin'             : information.get('profitMargins', 'N/A'),
      # Returns
      'Return on Equity'          : information.get('returnOnEquity', 'N/A'),
      'Return on Assets'          : information.get('returnOnAssets', 'N/A'),
      # Balance Sheet
      'Total Debt'                : information.get('totalDebt', 'N/A'),
      'Total Cash'                : information.get('totalCash', 'N/A'),
      'Debt to Equity'            : information.get('debtToEquity', 'N/A'),
      'Current Ratio'             : information.get('currentRatio', 'N/A'),
      'Quick Ratio'               : information.get('quickRatio', 'N/A'),
      # Cash Flow & Growth
      'Free Cash Flow'            : information.get('freeCashflow', 'N/A'),
      'Revenue Growth'            : information.get('revenueGrowth', 'N/A'),
      'Earnings Growth'           : information.get('earningsGrowth', 'N/A'),
      'Earnings Quarterly Growth' : information.get('earningsQuarterlyGrowth', 'N/A'),
    }


if __name__ == "__main__": 

  result = get_metrics(input("Enter ticker symbol: "))

  if result is None:
    print("Ticker symbol does not exist")
  else:
    print(result)