from concurrent.futures import ThreadPoolExecutor
from models.chatgpt_model import chatgpt_response
from models.gemini_model import gemini_response
from models.huggingface_model import hf_response
def run_parallel(prompt:str)->dict:
    results={} #empty dictionary where our prompt results are stored.
    with ThreadPoolExecutor(max_workers=3)as executor:
        futures={
            "ChatGPT":executor.submit(chatgpt_response,prompt),
            "Gemini":executor.submit(gemini_response,prompt),
            "Hugging-AI":executor.submit(hf_response,prompt),    #executor.submit() is an starting thread to execute multiple threads.
        }
        for model,future in futures.items():
            try:
                results[model]=future.result()   #to get the variables outputs to text format we use this 
            except Exception as e:
                results[model]=f"Error:{str(e)}"
    return results