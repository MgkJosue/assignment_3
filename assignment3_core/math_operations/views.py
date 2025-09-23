from django.shortcuts import render
from django.http import HttpResponse

def math_form(request):
    """View to display the form and process the data"""
    if request.method == 'POST':
        try:
            # Get values from the form
            x = float(request.POST.get('x', 0))
            y = float(request.POST.get('y', 0))
            z = float(request.POST.get('z', 0))
            
            # Validation to avoid division by zero
            if z == 0:
                return render(request, 'math_operations/math_form.html', {
                    'error': 'Z cannot be zero (used for division and modulo)'
                })
            
            # Save original values
            original_x = x
            original_y = y
            original_z = z
            
            # Perform operations step by step according to assignment
            # 1. x += y
            x += y
            step1 = x
            
            # 2. x -= z
            x -= z
            step2 = x
            
            # 3. x *= y
            x *= y
            step3 = x
            
            # 4. x %= z
            x %= z
            step4 = x
            
            # 5. x /= z
            x /= z
            step5 = x
            
            # Final result: x + y + z (using the final x)
            final_result = x + original_y + original_z
            
            # Prepare context for the template
            context = {
                'original_x': original_x,
                'original_y': original_y,
                'original_z': original_z,
                'step1': step1,
                'step2': step2,
                'step3': step3,
                'step4': step4,
                'step5': step5,
                'final_result': final_result,
            }
            
            return render(request, 'math_operations/results.html', context)
            
        except ValueError:
            return render(request, 'math_operations/math_form.html', {
                'error': 'Please enter valid numbers'
            })
        except Exception as e:
            return render(request, 'math_operations/math_form.html', {
                'error': f'Calculation error: {str(e)}'
            })
    
    # GET request - show empty form
    return render(request, 'math_operations/math_form.html')