import streamlit as st
import math

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the geometric sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_series_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a finite geometric series.
    
    Args:
        first_term (float): The first term of the series
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms in the series
    
    Returns:
        float: The sum of the geometric series
    """
    if common_ratio == 1:
        # Special case: when r = 1, sum = n * a
        return num_terms * first_term
    else:
        # General formula: S_n = a * (1 - r^n) / (1 - r)
        return first_term * (1 - common_ratio**num_terms) / (1 - common_ratio)

def calculate_infinite_geometric_series_sum(first_term, common_ratio):
    """
    Calculate the sum of an infinite geometric series (if it converges).
    
    Args:
        first_term (float): The first term of the series
        common_ratio (float): The common ratio between consecutive terms
    
    Returns:
        tuple: (converges, sum) where converges is bool and sum is float or None
    """
    if abs(common_ratio) < 1:
        # Series converges: S = a / (1 - r)
        return True, first_term / (1 - common_ratio)
    else:
        # Series diverges
        return False, None

def validate_inputs(first_term, param2, num_terms, sequence_type="arithmetic"):
    """
    Validate user inputs for the sequence generator.
    
    Args:
        first_term (float): The first term of the sequence
        param2 (float): Common difference (arithmetic) or common ratio (geometric)
        num_terms (int): The number of terms to generate
        sequence_type (str): "arithmetic" or "geometric"
    
    Returns:
        tuple: (is_valid, error_message)
    """
    # Check if number of terms is positive
    if num_terms <= 0:
        return False, "Number of terms must be a positive integer greater than 0."
    
    # Check if number of terms is reasonable (prevent excessive computation)
    if num_terms > 10000:
        return False, "Number of terms must be 10,000 or less to prevent performance issues."
    
    # Additional validation for geometric sequences
    if sequence_type == "geometric":
        # Check for potential overflow issues with large exponents
        if abs(param2) > 10 and num_terms > 100:
            return False, "For large common ratios, please limit the number of terms to prevent overflow."
        
        # Warn about very small ratios that might lead to underflow
        if abs(param2) < 1e-10 and param2 != 0:
            return False, "Common ratio is too small and may cause numerical issues."
    
    return True, ""

def main():
    # Set page title and configuration
    st.set_page_config(
        page_title="Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Sequence Generator")
    st.write("Generate arithmetic or geometric sequences with customizable parameters.")
    
    # Sequence type selector
    st.header("Sequence Type")
    sequence_type = st.radio(
        "Choose sequence type:",
        options=["Arithmetic", "Geometric"],
        help="Arithmetic: constant difference between terms | Geometric: constant ratio between terms"
    )
    
    # Create input section
    st.header("Input Parameters")
    
    # Create three columns for input fields
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term",
            value=1.0,
            step=1.0,
            help="The first number in the sequence"
        )
    
    with col2:
        if sequence_type == "Arithmetic":
            param2 = st.number_input(
                "Common Difference",
                value=1.0,
                step=1.0,
                help="The difference between consecutive terms"
            )
        else:  # Geometric
            param2 = st.number_input(
                "Common Ratio",
                value=2.0,
                step=0.1,
                help="The ratio between consecutive terms"
            )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms",
            min_value=1,
            max_value=10000,
            value=10,
            step=1,
            help="How many terms to generate (max 10,000)"
        )
    
    # Validate inputs
    sequence_type_lower = sequence_type.lower()
    is_valid, error_message = validate_inputs(first_term, param2, num_terms, sequence_type_lower)
    
    if not is_valid:
        st.error(error_message)
        return
    
    # Generate sequence button
    if st.button("Generate Sequence", type="primary"):
        # Generate the sequence based on type
        try:
            if sequence_type == "Arithmetic":
                sequence = generate_arithmetic_sequence(first_term, param2, int(num_terms))
                formula = f"a_n = {first_term} + (n-1) \\times {param2}"
                param_name = "Common Difference"
            else:  # Geometric
                sequence = generate_geometric_sequence(first_term, param2, int(num_terms))
                formula = f"a_n = {first_term} \\times {param2}^{{n-1}}"
                param_name = "Common Ratio"
            
            # Display results
            st.header("Generated Sequence")
            
            # Show sequence formula
            st.subheader("Formula")
            st.latex(formula)
            
            # Display sequence information
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("First Term", first_term)
            with col2:
                st.metric(param_name, param2)
            with col3:
                st.metric("Number of Terms", int(num_terms))
            
            # Display the sequence
            st.subheader("Sequence Terms")
            
            # Format sequence for display
            if num_terms <= 50:
                # For smaller sequences, display all terms in a nice format
                sequence_str = ", ".join([str(term) for term in sequence])
                st.write(f"**Sequence:** {sequence_str}")
            else:
                # For larger sequences, show first few and last few terms
                first_10 = sequence[:10]
                last_10 = sequence[-10:]
                first_str = ", ".join([str(term) for term in first_10])
                last_str = ", ".join([str(term) for term in last_10])
                st.write(f"**First 10 terms:** {first_str}")
                st.write("...")
                st.write(f"**Last 10 terms:** {last_str}")
            
            # Show additional information
            st.subheader("Sequence Statistics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Last Term", sequence[-1])
            with col2:
                if sequence_type == "Geometric":
                    # Calculate geometric series sum
                    series_sum = calculate_geometric_series_sum(first_term, param2, int(num_terms))
                    st.metric("Sum of Series", f"{series_sum:.6f}")
                else:
                    st.metric("Sum of Sequence", sum(sequence))
            with col3:
                average = sum(sequence) / len(sequence)
                st.metric("Average", f"{average:.2f}")
            
            # Option to download sequence as text
            sequence_text = "\n".join([f"Term {i+1}: {term}" for i, term in enumerate(sequence)])
            file_prefix = "arithmetic" if sequence_type == "Arithmetic" else "geometric"
            st.download_button(
                label="Download Sequence as Text",
                data=sequence_text,
                file_name=f"{file_prefix}_sequence_{first_term}_{param2}_{num_terms}.txt",
                mime="text/plain"
            )
            
        except Exception as e:
            st.error(f"An error occurred while generating the sequence: {str(e)}")
    
    # Auto-generate preview for small sequences
    if num_terms <= 20 and is_valid:
        st.header("Preview")
        if sequence_type == "Arithmetic":
            preview_sequence = generate_arithmetic_sequence(first_term, param2, int(num_terms))
        else:  # Geometric
            preview_sequence = generate_geometric_sequence(first_term, param2, int(num_terms))
        preview_str = ", ".join([str(term) for term in preview_sequence])
        st.write(f"**Preview:** {preview_str}")
    
    # Add information section based on sequence type
    if sequence_type == "Arithmetic":
        st.header("About Arithmetic Sequences")
        st.write("""
        An **arithmetic sequence** is a sequence of numbers where the difference between consecutive terms is constant. 
        This difference is called the **common difference**.
        
        **Formula:** a_n = a_1 + (n-1) × d
        
        Where:
        - a_n is the nth term
        - a_1 is the first term
        - d is the common difference
        - n is the term number
        
        **Examples:**
        - 2, 5, 8, 11, 14... (first term = 2, common difference = 3)
        - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
        - 1, 1, 1, 1, 1... (first term = 1, common difference = 0)
        """)
    else:  # Geometric
        st.header("About Geometric Sequences")
        st.write("""
        A **geometric sequence** is a sequence of numbers where each term after the first is found by multiplying 
        the previous term by a fixed, non-zero number called the **common ratio**.
        
        **Formula:** a_n = a_1 × r^(n-1)
        
        Where:
        - a_n is the nth term
        - a_1 is the first term
        - r is the common ratio
        - n is the term number
        
        **Geometric Series Sum (finite):** S_n = a_1 × (1 - r^n) / (1 - r) when r ≠ 1
        
        **Examples:**
        - 2, 6, 18, 54, 162... (first term = 2, common ratio = 3)
        - 100, 50, 25, 12.5... (first term = 100, common ratio = 0.5)
        - 1, -2, 4, -8, 16... (first term = 1, common ratio = -2)
        """)
        
        # Add infinite series convergence info for geometric sequences
        converges, infinite_sum = calculate_infinite_geometric_series_sum(first_term, param2)
        if converges:
            st.info(f"💡 **Infinite Series:** When |r| < 1, the infinite geometric series converges to: {infinite_sum:.6f}")
        else:
            st.warning("⚠️ **Infinite Series:** This geometric series does not converge (|r| ≥ 1)")
    
    # Add app download section at the bottom
    st.header("Download This App")
    
    # Read the current app.py file to provide for download
    with open(__file__, 'r') as f:
        app_content = f.read()
    
    st.download_button(
        label="📱 Download App Source Code (app.py)",
        data=app_content,
        file_name="arithmetic_sequence_generator.py",
        mime="text/plain",
        help="Download the complete Python source code for this Streamlit app"
    )

if __name__ == "__main__":
    main()
