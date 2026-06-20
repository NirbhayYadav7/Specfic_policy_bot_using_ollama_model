from flask import Flask, render_template, request
import ollama
from pdf_reader import read_pdfs

app = Flask(__name__, template_folder=".")


policy_txt = read_pdfs("policies_pdf")

@app.route("/", methods=["GET", "POST"])
def chat():
    answer = ""

    if request.method == "POST":
        question = request.form["question"]
        response = ollama.chat(model="qwen2.5:0.5b",
                               messages=[
                                   {"role": "system",
                                    "content": f"""
                                          {policy_txt}
                                          you are a policy assistant.
                                          rules:
                                          1. Answer the question based on the information provided in the policy_txt.
                                          2. Do not provide any information that is not present in the policy_txt.
                                          3. Always refer to the policy_txt for answering questions.
                                          4. Do not make assumptions or provide information that is not explicitly stated in the policy_txt.
                                          5. Do not use your own knowledge or information from outside sources to answer the question. 
                                          6. if the the answer is not found in in word-for-word form in the policy_txt, respond exactly:
                                                "Information not found in our policy."

                                        """
                                    },
                                      {
                                          "role": "user", 
                                          "content": question
                                      }
                                  ]
                                )
        answer = response['message']['content']

    return render_template("index.html",answer=answer)   

if __name__ == "__main__":
    app.run(debug=True)         



