-- ASYLUM DIGITAL - struttura del database PostgreSQL
-- Le tabelle vengono create automaticamente da 'python init_db.py' (modelli in backend/app/models.py).
-- Questo file e' l'esportazione della struttura risultante, utile come documentazione.

-- Name: public; Type: SCHEMA; Schema: -; Owner: -

-- *not* creating schema, since initdb creates it

-- Name: SCHEMA public; Type: COMMENT; Schema: -; Owner: -

COMMENT ON SCHEMA public IS '';

-- Name: bookings; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.bookings (
    id integer NOT NULL,
    user_id integer NOT NULL,
    visit_date date NOT NULL,
    time_slot character varying(5) NOT NULL,
    people integer NOT NULL,
    total numeric(8,2) NOT NULL,
    status character varying(20) NOT NULL,
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    CONSTRAINT ck_bookings_people CHECK ((people > 0)),
    CONSTRAINT ck_bookings_status CHECK (((status)::text = ANY ((ARRAY['in_attesa'::character varying, 'confermata'::character varying, 'annullata'::character varying])::text[])))
);

-- Name: bookings_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.bookings_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: bookings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.bookings_id_seq OWNED BY public.bookings.id;

-- Name: categories; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.categories (
    id integer NOT NULL,
    name character varying(80) NOT NULL
);

-- Name: categories_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.categories_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: categories_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.categories_id_seq OWNED BY public.categories.id;

-- Name: cultural_items; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.cultural_items (
    id integer NOT NULL,
    title character varying(160) NOT NULL,
    inventory_code character varying(40) NOT NULL,
    description text NOT NULL,
    image character varying(200),
    category_id integer NOT NULL,
    room_id integer,
    is_demo boolean NOT NULL
);

-- Name: cultural_items_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.cultural_items_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: cultural_items_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.cultural_items_id_seq OWNED BY public.cultural_items.id;

-- Name: feedback; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.feedback (
    id integer NOT NULL,
    user_id integer,
    rating integer NOT NULL,
    comment text,
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    CONSTRAINT ck_feedback_rating CHECK (((rating >= 1) AND (rating <= 5)))
);

-- Name: feedback_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.feedback_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: feedback_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.feedback_id_seq OWNED BY public.feedback.id;

-- Name: rooms; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.rooms (
    id integer NOT NULL,
    name character varying(120) NOT NULL,
    description text NOT NULL,
    image character varying(200),
    "position" integer NOT NULL
);

-- Name: rooms_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.rooms_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: rooms_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.rooms_id_seq OWNED BY public.rooms.id;

-- Name: tariffs; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.tariffs (
    id integer NOT NULL,
    name character varying(80) NOT NULL,
    price numeric(6,2) NOT NULL,
    note character varying(200),
    CONSTRAINT ck_tariffs_price CHECK ((price >= (0)::numeric))
);

-- Name: tariffs_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.tariffs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: tariffs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.tariffs_id_seq OWNED BY public.tariffs.id;

-- Name: tickets; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.tickets (
    id integer NOT NULL,
    booking_id integer NOT NULL,
    tariff_id integer NOT NULL,
    quantity integer NOT NULL,
    unit_price numeric(6,2) NOT NULL,
    CONSTRAINT ck_tickets_quantity CHECK ((quantity > 0))
);

-- Name: tickets_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.tickets_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: tickets_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.tickets_id_seq OWNED BY public.tickets.id;

-- Name: users; Type: TABLE; Schema: public; Owner: -

CREATE TABLE public.users (
    id integer NOT NULL,
    first_name character varying(80) NOT NULL,
    last_name character varying(80) NOT NULL,
    email character varying(254) NOT NULL,
    password_hash character varying(100) NOT NULL,
    role character varying(20) NOT NULL,
    city character varying(80),
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    CONSTRAINT ck_users_role CHECK (((role)::text = ANY ((ARRAY['admin'::character varying, 'visitor'::character varying])::text[])))
);

-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: -

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;

-- Name: bookings id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.bookings ALTER COLUMN id SET DEFAULT nextval('public.bookings_id_seq'::regclass);

-- Name: categories id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.categories ALTER COLUMN id SET DEFAULT nextval('public.categories_id_seq'::regclass);

-- Name: cultural_items id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.cultural_items ALTER COLUMN id SET DEFAULT nextval('public.cultural_items_id_seq'::regclass);

-- Name: feedback id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.feedback ALTER COLUMN id SET DEFAULT nextval('public.feedback_id_seq'::regclass);

-- Name: rooms id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.rooms ALTER COLUMN id SET DEFAULT nextval('public.rooms_id_seq'::regclass);

-- Name: tariffs id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.tariffs ALTER COLUMN id SET DEFAULT nextval('public.tariffs_id_seq'::regclass);

-- Name: tickets id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.tickets ALTER COLUMN id SET DEFAULT nextval('public.tickets_id_seq'::regclass);

-- Name: users id; Type: DEFAULT; Schema: public; Owner: -

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);

-- Name: bookings bookings_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.bookings
    ADD CONSTRAINT bookings_pkey PRIMARY KEY (id);

-- Name: categories categories_name_key; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.categories
    ADD CONSTRAINT categories_name_key UNIQUE (name);

-- Name: categories categories_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.categories
    ADD CONSTRAINT categories_pkey PRIMARY KEY (id);

-- Name: cultural_items cultural_items_inventory_code_key; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.cultural_items
    ADD CONSTRAINT cultural_items_inventory_code_key UNIQUE (inventory_code);

-- Name: cultural_items cultural_items_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.cultural_items
    ADD CONSTRAINT cultural_items_pkey PRIMARY KEY (id);

-- Name: feedback feedback_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.feedback
    ADD CONSTRAINT feedback_pkey PRIMARY KEY (id);

-- Name: rooms rooms_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.rooms
    ADD CONSTRAINT rooms_pkey PRIMARY KEY (id);

-- Name: tariffs tariffs_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.tariffs
    ADD CONSTRAINT tariffs_pkey PRIMARY KEY (id);

-- Name: tickets tickets_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.tickets
    ADD CONSTRAINT tickets_pkey PRIMARY KEY (id);

-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);

-- Name: ix_bookings_user_id; Type: INDEX; Schema: public; Owner: -

CREATE INDEX ix_bookings_user_id ON public.bookings USING btree (user_id);

-- Name: ix_bookings_visit_date; Type: INDEX; Schema: public; Owner: -

CREATE INDEX ix_bookings_visit_date ON public.bookings USING btree (visit_date);

-- Name: ix_users_email; Type: INDEX; Schema: public; Owner: -

CREATE UNIQUE INDEX ix_users_email ON public.users USING btree (email);

-- Name: bookings bookings_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.bookings
    ADD CONSTRAINT bookings_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;

-- Name: cultural_items cultural_items_category_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.cultural_items
    ADD CONSTRAINT cultural_items_category_id_fkey FOREIGN KEY (category_id) REFERENCES public.categories(id);

-- Name: cultural_items cultural_items_room_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.cultural_items
    ADD CONSTRAINT cultural_items_room_id_fkey FOREIGN KEY (room_id) REFERENCES public.rooms(id) ON DELETE SET NULL;

-- Name: feedback feedback_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.feedback
    ADD CONSTRAINT feedback_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE SET NULL;

-- Name: tickets tickets_booking_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.tickets
    ADD CONSTRAINT tickets_booking_id_fkey FOREIGN KEY (booking_id) REFERENCES public.bookings(id) ON DELETE CASCADE;

-- Name: tickets tickets_tariff_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -

ALTER TABLE ONLY public.tickets
    ADD CONSTRAINT tickets_tariff_id_fkey FOREIGN KEY (tariff_id) REFERENCES public.tariffs(id);

