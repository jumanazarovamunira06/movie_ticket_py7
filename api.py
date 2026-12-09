from fastapi import APIRouter,HTTPException, status

from schemas import TicketCreate,TicketOut

api_router=APIRouter(prefix='/api/Tickets')


tickets=[]
current_ticket_id=1


@api_router.post("/",response_model=TicketOut)
def create_ticket(ticket_in: TicketCreate): 
    global current_ticket_id
    
    for sold_ticket in tickets:
        if (sold_ticket["seat_number"] == ticket_in.seat_number and 
            sold_ticket["movie_name"] == ticket_in.movie_name):
            raise HTTPException(status_code=409 ,detail="bu bilet allaqachon sotilgan") 
        
    price =80000 if ticket_in.is_vip else 40000
        
    new_ticket={
        "ticket_id":current_ticket_id,
        "customer_name": ticket_in.customer_name,
        "seat_number": ticket_in.seat_number,
        "movie_name":ticket_in.movie_name,
        "is_vip":ticket_in.is_vip,
        "price": price }

    tickets.append(new_ticket)
    current_ticket_id +=1
    return   new_ticket      

@api_router.get("/",response_model=list[TicketOut])
def get_all_tickets():
    
    return tickets


@api_router.get("/movies/{movie_name}/free-seats")
def get_free_seats(movie_name: str):
    sold = {t["seat_number"] for t in tickets if t["movie_name"] == movie_name}
    free = [seat for seat in range(1, 51) if seat not in sold]
    return {"movie_name": movie_name, "sold": len(sold), "free_count": len(free), "free_seats": free}


@api_router.get("/movies/{movie_name}", response_model=list[TicketOut])
def get_tickets_by_movie(movie_name: str):
    return [t for t in tickets if t["movie_name"] == movie_name]


@api_router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail=f"{ticket_id} raqamli bilet topilmadi")


@api_router.put("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, ticket_in: TicketCreate):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            for other in tickets:
                if (other["ticket_id"] != ticket_id and
                        other["seat_number"] == ticket_in.seat_number and
                        other["movie_name"] == ticket_in.movie_name):
                    raise HTTPException(status_code=409, detail="bu joy allaqachon band")
            ticket.update({
                "customer_name": ticket_in.customer_name,
                "seat_number": ticket_in.seat_number,
                "movie_name": ticket_in.movie_name,
                "is_vip": ticket_in.is_vip,
                "price": 80000 if ticket_in.is_vip else 40000,
            })
            return ticket
    raise HTTPException(status_code=404, detail=f"{ticket_id} raqamli bilet topilmadi")


@api_router.delete("/{ticket_id}")
def cancel_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            tickets.remove(ticket)
            return {"detail": "bilet bekor qilindi", "refund": ticket["price"]}
    raise HTTPException(status_code=404, detail=f"{ticket_id} raqamli bilet topilmadi")
