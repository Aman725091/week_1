import pandas as pd
import plotly.express as px

def data_visualization_tool():
    print("Welcome to the Data Visualization Tool!")

    try:
        # Load dataset
        file_path = input("Enter the path to your CSV file: ")
        df = pd.read_csv(file_path)
        print("\nColumns in the dataset:")
        print(df.columns.tolist())

        # Ask user to choose chart type
        chart_type = input("\nChoose chart type (scatter, line, bar, histogram, box): ").strip().lower()

        # Ask for required columns based on chart type
        if chart_type in ['scatter', 'line', 'bar']:
            x = input("Enter column name for X-axis: ").strip()
            y = input("Enter column name for Y-axis: ").strip()

            if chart_type == 'scatter':
                fig = px.scatter(df, x=x, y=y, title=f"{chart_type.title()} Plot of {y} vs {x}")
            elif chart_type == 'line':
                fig = px.line(df, x=x, y=y, title=f"{chart_type.title()} Plot of {y} vs {x}")
            else:
                fig = px.bar(df, x=x, y=y, title=f"{chart_type.title()} Chart of {y} by {x}")

        elif chart_type == 'histogram':
            col = input("Enter column name for histogram: ").strip()
            fig = px.histogram(df, x=col, title=f"Histogram of {col}")

        elif chart_type == 'box':
            col = input("Enter column name for box plot: ").strip()
            fig = px.box(df, y=col, title=f"Box Plot of {col}")

        else:
            print("Unsupported chart type.")
            return

        fig.show()

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Run the tool
data_visualization_tool()
